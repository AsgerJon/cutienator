"""
TestQRhiViewport asks each function of QRhiViewport what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiViewport

from tests.charon_test import CharonTest


class TestQRhiViewport(CharonTest):
  """The functions of QRhiViewport."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiViewport()
    self.other = QRhiViewport()

  def test_min_depth(self) -> None:
    """What 'minDepth' answers."""
    one, other = self.one, self.other
    #  float QRhiViewport::minDepth() const
    self.assertAnswer(one.minDepth(), 0.0)
    self.assertAnswer(other.minDepth(), 0.0)

  def test_max_depth(self) -> None:
    """What 'maxDepth' answers."""
    one, other = self.one, self.other
    #  float QRhiViewport::maxDepth() const
    self.assertAnswer(one.maxDepth(), 1.0)
    self.assertAnswer(other.maxDepth(), 1.0)

  def test_set_viewport(self) -> None:
    """What 'setViewport' answers."""
    one, other = self.one, self.other
    #  void QRhiViewport::setViewport(float x, float y, float w, float h)
    one.setViewport(1.5, 0.25, 3.0, -2.5)
    other.setViewport(0.25, 3.0, -2.5, 1.5)

  def test_set_min_depth(self) -> None:
    """What 'setMinDepth' answers."""
    one, other = self.one, self.other
    #  void QRhiViewport::setMinDepth(float minDepth)
    one.setMinDepth(1.5)
    self.assertAnswer(one.minDepth(), 1.5)
    other.setMinDepth(0.25)
    self.assertAnswer(other.minDepth(), 0.25)

  def test_set_max_depth(self) -> None:
    """What 'setMaxDepth' answers."""
    one, other = self.one, self.other
    #  void QRhiViewport::setMaxDepth(float maxDepth)
    one.setMaxDepth(1.5)
    self.assertAnswer(one.maxDepth(), 1.5)
    other.setMaxDepth(0.25)
    self.assertAnswer(other.maxDepth(), 0.25)

  def test_made(self) -> None:
    """What a new QRhiViewport answers."""
    one, other = self.one, self.other
    #  QRhiViewport::QRhiViewport()
    made = QRhiViewport()
    #  QRhiViewport::QRhiViewport(float x, float y, float w, float h, float
    #      minDepth, float maxDepth)
    made = QRhiViewport(1.5, 0.25, 3.0, -2.5, 1.5, 0.25)
    self.assertAnswer(made.minDepth(), 1.5)
    self.assertAnswer(made.maxDepth(), 0.25)
    made = QRhiViewport(0.25, 3.0, -2.5, 1.5, 0.25, 3.0)
    self.assertAnswer(made.minDepth(), 0.25)
    self.assertAnswer(made.maxDepth(), 3.0)
    made = QRhiViewport(1.5, 0.25, 3.0, -2.5)
    made = QRhiViewport(1.5, 0.25, 3.0, -2.5, 1.5)
    self.assertAnswer(made.minDepth(), 1.5)
    #  QRhiViewport::QRhiViewport(const QRhiViewport &other)
    made = QRhiViewport(other)
    made = QRhiViewport(one)
