"""
TestQSGClipNode asks each function of QSGClipNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QRectF
from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGClipNode

from tests.charon_test import CharonTest


class TestQSGClipNode(CharonTest):
  """The functions of QSGClipNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGClipNode()
    self.other = QSGClipNode()

  def test_is_rectangular(self) -> None:
    """What 'isRectangular' answers."""
    one, other = self.one, self.other
    #  bool QSGClipNode::isRectangular() const
    self.assertAnswer(one.isRectangular(), False)
    self.assertAnswer(other.isRectangular(), False)

  def test_clip_rect(self) -> None:
    """What 'clipRect' answers."""
    one, other = self.one, self.other
    #  QRectF QSGClipNode::clipRect() const
    self.assertAnswer(one.clipRect(), QRectF(0.0, 0.0, 0.0, 0.0))
    self.assertAnswer(other.clipRect(), QRectF(0.0, 0.0, 0.0, 0.0))

  def test_set_is_rectangular(self) -> None:
    """What 'setIsRectangular' answers."""
    one, other = self.one, self.other
    #  void QSGClipNode::setIsRectangular(bool rectHint)
    one.setIsRectangular(True)
    self.assertAnswer(one.isRectangular(), True)
    other.setIsRectangular(False)

  def test_set_clip_rect(self) -> None:
    """What 'setClipRect' answers."""
    one, other = self.one, self.other
    #  void QSGClipNode::setClipRect(const QRectF &a0)
    one.setClipRect(QRectF(1.5, 2.0, 40.0, 30.5))
    self.assertAnswer(one.clipRect(), QRectF(1.5, 2.0, 40.0, 30.5))
    other.setClipRect(QRectF(-5.25, 10.0, 25.0, 15.0))
    self.assertAnswer(other.clipRect(), QRectF(-5.25, 10.0, 25.0, 15.0))

  def test_made(self) -> None:
    """What a new QSGClipNode answers."""
    #  QSGClipNode::QSGClipNode()
    made = QSGClipNode()
