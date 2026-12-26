"""
TestQColorTransform asks each function of QColorTransform what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QColor, QColorTransform, QGuiApplication
from cutienator.QtGui import QRgba64

from tests.charon_test import CharonTest


class TestQColorTransform(CharonTest):
  """The functions of QColorTransform."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColorTransform()
    self.other = QColorTransform()

  def test_is_identity(self) -> None:
    """What 'isIdentity' answers."""
    one, other = self.one, self.other
    #  bool QColorTransform::isIdentity() const
    self.assertAnswer(one.isIdentity(), True)
    self.assertAnswer(other.isIdentity(), True)

  def test_map(self) -> None:
    """What 'map' answers."""
    one, other = self.one, self.other
    #  QRgb QColorTransform::map(QRgb argb) const
    self.assertAnswer(one.map(2), 2)
    self.assertAnswer(other.map(3), 3)
    #  QRgba64 QColorTransform::map(QRgba64 rgba64) const
    self.assertAnswer(
        one.map(QRgba64.fromRgba64(1000, 20000, 300, 65535)),
        QRgba64.fromRgba64(1000, 20000, 300, 65535))
    self.assertAnswer(
        other.map(QRgba64.fromRgba64(65535, 128, 4000, 30000)),
        QRgba64.fromRgba64(65535, 128, 4000, 30000))
    #  QColor QColorTransform::map(const QColor &color) const
    self.assertAnswer(one.map(QColor(12, 34, 56)), QColor(12, 34, 56, 255))
    self.assertAnswer(
        other.map(QColor(200, 100, 50, 128)), QColor(200, 100, 50, 128))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QColorTransform &ct1, const QColorTransform
    #      &ct2)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QColorTransform(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QColorTransform &ct1, const QColorTransform
    #      &ct2)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QColorTransform(), False)

  def test_made(self) -> None:
    """What a new QColorTransform answers."""
    one, other = self.one, self.other
    #  QColorTransform::QColorTransform()
    made = QColorTransform()
    #  QColorTransform::QColorTransform(const QColorTransform
    #      &colorTransform)
    made = QColorTransform(other)
    made = QColorTransform(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QColorTransform::swap(QColorTransform &other)
    one.swap(other)
    other.swap(one)
