"""
TestQCanvasPainterItemRenderer asks each function of
QCanvasPainterItemRenderer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCanvasPainter import QCanvasPainterItemRenderer
from cutienator.QtWidgets import QApplication

from tests.charon_test import CharonTest


class TestQCanvasPainterItemRenderer(CharonTest):
  """The functions of QCanvasPainterItemRenderer."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QCanvasPainterItemRenderer()
    self.other = QCanvasPainterItemRenderer()

  def test_has_shared_painter(self) -> None:
    """What 'hasSharedPainter' answers."""
    one, other = self.one, self.other
    #  bool QCanvasPainterItemRenderer::hasSharedPainter() const
    self.assertAnswer(one.hasSharedPainter(), True)
    self.assertAnswer(other.hasSharedPainter(), True)

  def test_set_shared_painter(self) -> None:
    """What 'setSharedPainter' answers."""
    one, other = self.one, self.other
    #  void QCanvasPainterItemRenderer::setSharedPainter(bool enable)
    one.setSharedPainter(True)
    other.setSharedPainter(False)
    self.assertAnswer(other.hasSharedPainter(), False)

  def test_made(self) -> None:
    """What a new QCanvasPainterItemRenderer answers."""
    #  QCanvasPainterItemRenderer::QCanvasPainterItemRenderer()
    made = QCanvasPainterItemRenderer()

class TestQCanvasPainterItemRendererOfQt(TestQCanvasPainterItemRenderer):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
