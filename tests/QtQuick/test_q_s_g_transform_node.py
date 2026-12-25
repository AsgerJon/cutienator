"""
TestQSGTransformNode asks each function of QSGTransformNode what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QMatrix4x4
from cutienator.QtQuick import QSGTransformNode

from tests.charon_test import CharonTest


class TestQSGTransformNode(CharonTest):
  """The functions of QSGTransformNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGTransformNode()
    self.other = QSGTransformNode()

  def test_matrix(self) -> None:
    """What 'matrix' answers."""
    one, other = self.one, self.other
    #  const QMatrix4x4 &QSGTransformNode::matrix() const
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_combined_matrix(self) -> None:
    """What 'combinedMatrix' answers."""
    one, other = self.one, self.other
    #  const QMatrix4x4 &QSGTransformNode::combinedMatrix() const
    self.assertAnswer(
        one.combinedMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.combinedMatrix(),
        QMatrix4x4(
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_matrix(self) -> None:
    """What 'setMatrix' answers."""
    one, other = self.one, self.other
    #  void QSGTransformNode::setMatrix(const QMatrix4x4 &matrix)
    one.setMatrix(
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        one.matrix(),
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setMatrix(
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.matrix(),
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_set_combined_matrix(self) -> None:
    """What 'setCombinedMatrix' answers."""
    one, other = self.one, self.other
    #  void QSGTransformNode::setCombinedMatrix(const QMatrix4x4 &matrix)
    one.setCombinedMatrix(
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        one.combinedMatrix(),
        QMatrix4x4(
            1.0,
            0.5,
            0.0,
            2.0,
            0.0,
            2.0,
            0.25,
            1.0,
            0.0,
            0.0,
            1.5,
            3.0,
            0.0,
            0.0,
            0.0,
            1.0))
    other.setCombinedMatrix(
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))
    self.assertAnswer(
        other.combinedMatrix(),
        QMatrix4x4(
            0.5,
            0.0,
            1.0,
            0.0,
            0.0,
            1.0,
            0.0,
            -2.0,
            -1.0,
            0.0,
            0.5,
            4.0,
            0.0,
            0.0,
            0.0,
            1.0))

  def test_made(self) -> None:
    """What a new QSGTransformNode answers."""
    #  QSGTransformNode::QSGTransformNode()
    made = QSGTransformNode()
