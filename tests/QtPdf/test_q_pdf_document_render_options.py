"""
TestQPdfDocumentRenderOptions asks each function of QPdfDocumentRenderOptions
what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRect, QSize
from cutienator.QtGui import QGuiApplication
from cutienator.QtPdf import QPdfDocumentRenderOptions

from tests.charon_test import CharonTest


class TestQPdfDocumentRenderOptions(CharonTest):
  """The functions of QPdfDocumentRenderOptions."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPdfDocumentRenderOptions()
    self.other = QPdfDocumentRenderOptions()

  def test_rotation(self) -> None:
    """What 'rotation' answers."""
    one, other = self.one, self.other
    #  Rotation QPdfDocumentRenderOptions::rotation() const
    self.assertAnswer(
        one.rotation(), QPdfDocumentRenderOptions.Rotation.NULL)
    self.assertAnswer(
        other.rotation(), QPdfDocumentRenderOptions.Rotation.NULL)

  def test_render_flags(self) -> None:
    """What 'renderFlags' answers."""
    one, other = self.one, self.other
    #  RenderFlags QPdfDocumentRenderOptions::renderFlags() const
    self.assertAnswer(
        one.renderFlags(), QPdfDocumentRenderOptions.RenderFlags.NULL)
    self.assertAnswer(
        other.renderFlags(), QPdfDocumentRenderOptions.RenderFlags.NULL)

  def test_scaled_clip_rect(self) -> None:
    """What 'scaledClipRect' answers."""
    one, other = self.one, self.other
    #  QRect QPdfDocumentRenderOptions::scaledClipRect() const
    self.assertAnswer(one.scaledClipRect(), QRect(0, 0, 0, 0))
    self.assertAnswer(other.scaledClipRect(), QRect(0, 0, 0, 0))

  def test_scaled_size(self) -> None:
    """What 'scaledSize' answers."""
    one, other = self.one, self.other
    #  QSize QPdfDocumentRenderOptions::scaledSize() const
    self.assertAnswer(one.scaledSize(), QSize(-1, -1))
    self.assertAnswer(other.scaledSize(), QSize(-1, -1))

  def test_set_rotation(self) -> None:
    """What 'setRotation' answers."""
    one, other = self.one, self.other
    #  void QPdfDocumentRenderOptions::setRotation(Rotation r)
    one.setRotation(QPdfDocumentRenderOptions.Rotation.Clockwise90)
    self.assertAnswer(
        one.rotation(), QPdfDocumentRenderOptions.Rotation.Clockwise90)
    other.setRotation(QPdfDocumentRenderOptions.Rotation.Clockwise270)
    self.assertAnswer(
        other.rotation(), QPdfDocumentRenderOptions.Rotation.Clockwise270)

  def test_set_render_flags(self) -> None:
    """What 'setRenderFlags' answers."""
    one, other = self.one, self.other
    #  void QPdfDocumentRenderOptions::setRenderFlags(RenderFlags r)
    one.setRenderFlags(QPdfDocumentRenderOptions.RenderFlags.Annotations)
    self.assertAnswer(
        one.renderFlags(), QPdfDocumentRenderOptions.RenderFlags.Annotations)
    other.setRenderFlags(QPdfDocumentRenderOptions.RenderFlags.PathAliased)
    self.assertAnswer(
        other.renderFlags(),
        QPdfDocumentRenderOptions.RenderFlags.PathAliased)

  def test_set_scaled_clip_rect(self) -> None:
    """What 'setScaledClipRect' answers."""
    one, other = self.one, self.other
    #  void QPdfDocumentRenderOptions::setScaledClipRect(const QRect &r)
    one.setScaledClipRect(QRect(2, 3, 40, 30))
    self.assertAnswer(one.scaledClipRect(), QRect(2, 3, 40, 30))
    other.setScaledClipRect(QRect(-5, 10, 25, 15))
    self.assertAnswer(other.scaledClipRect(), QRect(-5, 10, 25, 15))

  def test_set_scaled_size(self) -> None:
    """What 'setScaledSize' answers."""
    one, other = self.one, self.other
    #  void QPdfDocumentRenderOptions::setScaledSize(const QSize &s)
    one.setScaledSize(QSize(30, 20))
    self.assertAnswer(one.scaledSize(), QSize(30, 20))
    other.setScaledSize(QSize(7, 45))
    self.assertAnswer(other.scaledSize(), QSize(7, 45))

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPdfDocumentRenderOptions &lhs, const
    #      QPdfDocumentRenderOptions &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPdfDocumentRenderOptions(), True)

  def test_made(self) -> None:
    """What a new QPdfDocumentRenderOptions answers."""
    one, other = self.one, self.other
    #  QPdfDocumentRenderOptions::QPdfDocumentRenderOptions()
    made = QPdfDocumentRenderOptions()
    #  QPdfDocumentRenderOptions::QPdfDocumentRenderOptions(const
    #      QPdfDocumentRenderOptions &other)
    made = QPdfDocumentRenderOptions(other)
    made = QPdfDocumentRenderOptions(one)
