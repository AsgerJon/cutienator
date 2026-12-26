"""
TestQOffscreenSurface asks each function of QOffscreenSurface what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QOffscreenSurface, QScreen
from cutienator.QtGui import QSurfaceFormat

from tests.charon_test import CharonTest


class TestQOffscreenSurface(CharonTest):
  """The functions of QOffscreenSurface."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOffscreenSurface()
    self.other = QOffscreenSurface()

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat QOffscreenSurface::format() const
    given = one.format()
    self.assertIs(type(given), QSurfaceFormat)
    given = other.format()
    self.assertIs(type(given), QSurfaceFormat)

  def test_screen(self) -> None:
    """What 'screen' answers."""
    one, other = self.one, self.other
    #  QScreen *QOffscreenSurface::screen() const
    self.assertIs(type(one.screen()), QScreen)
    self.assertIs(type(other.screen()), QScreen)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QOffscreenSurface::setFormat(const QSurfaceFormat &format)
    one.setFormat(QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers))
    other.setFormat(QSurfaceFormat())

class TestQOffscreenSurfaceOfQt(TestQOffscreenSurface):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
