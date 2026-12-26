"""
TestQRhiDepthStencilClearValue asks each function of
QRhiDepthStencilClearValue what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiDepthStencilClearValue

from tests.charon_test import CharonTest


class TestQRhiDepthStencilClearValue(CharonTest):
  """The functions of QRhiDepthStencilClearValue."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiDepthStencilClearValue()
    self.other = QRhiDepthStencilClearValue()

  def test_depth_clear_value(self) -> None:
    """What 'depthClearValue' answers."""
    one, other = self.one, self.other
    #  float QRhiDepthStencilClearValue::depthClearValue() const
    self.assertAnswer(one.depthClearValue(), 1.0)
    self.assertAnswer(other.depthClearValue(), 1.0)

  def test_stencil_clear_value(self) -> None:
    """What 'stencilClearValue' answers."""
    one, other = self.one, self.other
    #  quint32 QRhiDepthStencilClearValue::stencilClearValue() const
    self.assertAnswer(one.stencilClearValue(), 0)
    self.assertAnswer(other.stencilClearValue(), 0)

  def test_set_depth_clear_value(self) -> None:
    """What 'setDepthClearValue' answers."""
    one, other = self.one, self.other
    #  void QRhiDepthStencilClearValue::setDepthClearValue(float d)
    one.setDepthClearValue(1.5)
    self.assertAnswer(one.depthClearValue(), 1.5)
    other.setDepthClearValue(0.25)
    self.assertAnswer(other.depthClearValue(), 0.25)

  def test_set_stencil_clear_value(self) -> None:
    """What 'setStencilClearValue' answers."""
    one, other = self.one, self.other
    #  void QRhiDepthStencilClearValue::setStencilClearValue(quint32 s)
    one.setStencilClearValue(2)
    self.assertAnswer(one.stencilClearValue(), 2)
    other.setStencilClearValue(3)
    self.assertAnswer(other.stencilClearValue(), 3)

  def test_made(self) -> None:
    """What a new QRhiDepthStencilClearValue answers."""
    one, other = self.one, self.other
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue()
    made = QRhiDepthStencilClearValue()
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(float d,
    #      quint32 s)
    made = QRhiDepthStencilClearValue(1.5, 2)
    self.assertAnswer(made.depthClearValue(), 1.5)
    self.assertAnswer(made.stencilClearValue(), 2)
    made = QRhiDepthStencilClearValue(0.25, 3)
    self.assertAnswer(made.depthClearValue(), 0.25)
    self.assertAnswer(made.stencilClearValue(), 3)
    #  QRhiDepthStencilClearValue::QRhiDepthStencilClearValue(const
    #      QRhiDepthStencilClearValue &other)
    made = QRhiDepthStencilClearValue(other)
    made = QRhiDepthStencilClearValue(one)
