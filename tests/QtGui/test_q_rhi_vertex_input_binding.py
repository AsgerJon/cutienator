"""
TestQRhiVertexInputBinding asks each function of QRhiVertexInputBinding what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QRhiVertexInputBinding

from tests.charon_test import CharonTest


class TestQRhiVertexInputBinding(CharonTest):
  """The functions of QRhiVertexInputBinding."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRhiVertexInputBinding()
    self.other = QRhiVertexInputBinding()

  def test_stride(self) -> None:
    """What 'stride' answers."""
    one, other = self.one, self.other
    #  quint32 QRhiVertexInputBinding::stride() const
    self.assertAnswer(one.stride(), 0)
    self.assertAnswer(other.stride(), 0)

  def test_classification(self) -> None:
    """What 'classification' answers."""
    one, other = self.one, self.other
    #  Classification QRhiVertexInputBinding::classification() const
    self.assertAnswer(
        one.classification(),
        QRhiVertexInputBinding.Classification.PerVertex)
    self.assertAnswer(
        other.classification(),
        QRhiVertexInputBinding.Classification.PerVertex)

  def test_instance_step_rate(self) -> None:
    """What 'instanceStepRate' answers."""
    one, other = self.one, self.other
    #  quint32 QRhiVertexInputBinding::instanceStepRate() const
    self.assertAnswer(one.instanceStepRate(), 1)
    self.assertAnswer(other.instanceStepRate(), 1)

  def test_set_stride(self) -> None:
    """What 'setStride' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputBinding::setStride(quint32 s)
    one.setStride(2)
    self.assertAnswer(one.stride(), 2)
    other.setStride(3)
    self.assertAnswer(other.stride(), 3)

  def test_set_classification(self) -> None:
    """What 'setClassification' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputBinding::setClassification(Classification c)
    one.setClassification(QRhiVertexInputBinding.Classification.PerInstance)
    self.assertAnswer(
        one.classification(),
        QRhiVertexInputBinding.Classification.PerInstance)
    other.setClassification(
        QRhiVertexInputBinding.Classification.PerInstance)
    self.assertAnswer(
        other.classification(),
        QRhiVertexInputBinding.Classification.PerInstance)

  def test_set_instance_step_rate(self) -> None:
    """What 'setInstanceStepRate' answers."""
    one, other = self.one, self.other
    #  void QRhiVertexInputBinding::setInstanceStepRate(quint32 rate)
    one.setInstanceStepRate(2)
    self.assertAnswer(one.instanceStepRate(), 2)
    other.setInstanceStepRate(3)
    self.assertAnswer(other.instanceStepRate(), 3)

  def test_made(self) -> None:
    """What a new QRhiVertexInputBinding answers."""
    one, other = self.one, self.other
    #  QRhiVertexInputBinding::QRhiVertexInputBinding()
    made = QRhiVertexInputBinding()
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(quint32 stride,
    #      Classification cls, quint32 stepRate)
    made = QRhiVertexInputBinding(
        2, QRhiVertexInputBinding.Classification.PerInstance, 3)
    self.assertAnswer(made.stride(), 2)
    self.assertAnswer(
        made.classification(),
        QRhiVertexInputBinding.Classification.PerInstance)
    self.assertAnswer(made.instanceStepRate(), 3)
    made = QRhiVertexInputBinding(
        3, QRhiVertexInputBinding.Classification.PerInstance, 5)
    self.assertAnswer(made.stride(), 3)
    self.assertAnswer(
        made.classification(),
        QRhiVertexInputBinding.Classification.PerInstance)
    self.assertAnswer(made.instanceStepRate(), 5)
    made = QRhiVertexInputBinding(2)
    self.assertAnswer(made.stride(), 2)
    made = QRhiVertexInputBinding(
        2, QRhiVertexInputBinding.Classification.PerInstance)
    self.assertAnswer(made.stride(), 2)
    self.assertAnswer(
        made.classification(),
        QRhiVertexInputBinding.Classification.PerInstance)
    #  QRhiVertexInputBinding::QRhiVertexInputBinding(const
    #      QRhiVertexInputBinding &other)
    made = QRhiVertexInputBinding(other)
    made = QRhiVertexInputBinding(one)
