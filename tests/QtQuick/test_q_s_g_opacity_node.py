"""
TestQSGOpacityNode asks each function of QSGOpacityNode what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGOpacityNode

from tests.charon_test import CharonTest


class TestQSGOpacityNode(CharonTest):
  """The functions of QSGOpacityNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGOpacityNode()
    self.other = QSGOpacityNode()

  def test_opacity(self) -> None:
    """What 'opacity' answers."""
    one, other = self.one, self.other
    #  qreal QSGOpacityNode::opacity() const
    self.assertAnswer(one.opacity(), 1.0)
    self.assertAnswer(other.opacity(), 1.0)

  def test_combined_opacity(self) -> None:
    """What 'combinedOpacity' answers."""
    one, other = self.one, self.other
    #  qreal QSGOpacityNode::combinedOpacity() const
    self.assertAnswer(one.combinedOpacity(), 1.0)
    self.assertAnswer(other.combinedOpacity(), 1.0)

  def test_is_subtree_blocked(self) -> None:
    """What 'isSubtreeBlocked' answers."""
    one, other = self.one, self.other
    #  bool QSGOpacityNode::isSubtreeBlocked() const
    self.assertAnswer(one.isSubtreeBlocked(), False)
    self.assertAnswer(other.isSubtreeBlocked(), False)

  def test_set_opacity(self) -> None:
    """What 'setOpacity' answers."""
    one, other = self.one, self.other
    #  void QSGOpacityNode::setOpacity(qreal opacity)
    one.setOpacity(1.5)
    other.setOpacity(0.25)
    self.assertAnswer(other.opacity(), 0.25)

  def test_set_combined_opacity(self) -> None:
    """What 'setCombinedOpacity' answers."""
    one, other = self.one, self.other
    #  void QSGOpacityNode::setCombinedOpacity(qreal opacity)
    one.setCombinedOpacity(1.5)
    self.assertAnswer(one.combinedOpacity(), 1.5)
    other.setCombinedOpacity(0.25)
    self.assertAnswer(other.combinedOpacity(), 0.25)

  def test_made(self) -> None:
    """What a new QSGOpacityNode answers."""
    #  QSGOpacityNode::QSGOpacityNode()
    made = QSGOpacityNode()

class TestQSGOpacityNodeOfQt(TestQSGOpacityNode):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
