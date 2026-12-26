"""
TestQColormap asks each function of QColormap what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QList
from cutienator.QtGui import QColor
from cutienator.QtWidgets import QApplication, QColormap

from tests.charon_test import CharonTest


class TestQColormap(CharonTest):
  """The functions of QColormap."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QColormap.instance()
    self.other = QColormap.instance()

  def test_instance(self) -> None:
    """What 'instance' answers."""
    #  QColormap QColormap::instance(int screen)
    given = QColormap.instance(2)
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))
    given = QColormap.instance(3)
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))
    given = QColormap.instance()
    self.assertIs(type(given), QColormap)
    self.assertAnswer(given.mode(), QColormap.Mode.Direct)
    self.assertAnswer(given.size(), -1)
    self.assertAnswer(given.colormap(), QList[QColor]([]))

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  Mode QColormap::mode() const
    self.assertAnswer(one.mode(), QColormap.Mode.Direct)
    self.assertAnswer(other.mode(), QColormap.Mode.Direct)

  def test_size(self) -> None:
    """What 'size' answers."""
    one, other = self.one, self.other
    #  int QColormap::size() const
    self.assertAnswer(one.size(), -1)
    self.assertAnswer(other.size(), -1)

  def test_pixel(self) -> None:
    """What 'pixel' answers."""
    one, other = self.one, self.other
    #  uint QColormap::pixel(const QColor &color) const
    self.assertAnswer(one.pixel(QColor(12, 34, 56)), 4278985272)
    self.assertAnswer(other.pixel(QColor(200, 100, 50, 128)), 4291322930)

  def test_color_at(self) -> None:
    """What 'colorAt' answers."""
    one, other = self.one, self.other
    #  const QColor QColormap::colorAt(uint pixel) const
    self.assertAnswer(one.colorAt(2), QColor(0, 0, 2, 255))
    self.assertAnswer(other.colorAt(3), QColor(0, 0, 3, 255))

  def test_colormap(self) -> None:
    """What 'colormap' answers."""
    one, other = self.one, self.other
    #  const QList<QColor> QColormap::colormap() const
    self.assertAnswer(one.colormap(), QList[QColor]([]))
    self.assertAnswer(other.colormap(), QList[QColor]([]))

  def test_made(self) -> None:
    """What a new QColormap answers."""
    one, other = self.one, self.other
    #  QColormap::QColormap(const QColormap &colormap)
    made = QColormap(other)
    made = QColormap(one)
