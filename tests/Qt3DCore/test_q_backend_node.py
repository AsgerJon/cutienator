"""
TestQBackendNode asks each function of QBackendNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QBackendNode, QNode, QNodeId
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBackendNode(CharonTest):
  """The functions of QBackendNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBackendNode(QBackendNode.Mode.ReadWrite)
    self.other = QBackendNode()

  def test_peer_id(self) -> None:
    """What 'peerId' answers."""
    one, other = self.one, self.other
    #  QNodeId Qt3DCore::QBackendNode::peerId() const
    given = one.peerId()
    self.assertIs(type(given), QNodeId)
    given = other.peerId()
    self.assertIs(type(given), QNodeId)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QBackendNode::isEnabled() const
    self.assertAnswer(one.isEnabled(), False)
    self.assertAnswer(other.isEnabled(), False)

  def test_mode(self) -> None:
    """What 'mode' answers."""
    one, other = self.one, self.other
    #  Mode Qt3DCore::QBackendNode::mode() const
    self.assertAnswer(one.mode(), QBackendNode.Mode.ReadWrite)
    self.assertAnswer(other.mode(), QBackendNode.Mode.ReadOnly)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBackendNode::setEnabled(bool enabled)
    one.setEnabled(True)
    self.assertAnswer(one.isEnabled(), True)
    other.setEnabled(False)

  def test_made(self) -> None:
    """What a new QBackendNode answers."""
    #  Qt3DCore::QBackendNode::QBackendNode(Mode mode)
    made = QBackendNode(QBackendNode.Mode.ReadWrite)
    made = QBackendNode(QBackendNode.Mode.ReadWrite)
    made = QBackendNode()
    self.assertAnswer(made.mode(), QBackendNode.Mode.ReadOnly)

  def test_sync_from_front_end(self) -> None:
    """What 'syncFromFrontEnd' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QBackendNode::syncFromFrontEnd(const QNode *frontEnd,
    #      bool firstTime)
    frontEnd = QNode()
    one.syncFromFrontEnd(frontEnd, True)
    frontEnd2 = QNode()
    other.syncFromFrontEnd(frontEnd2, False)

class TestQBackendNodeOfQt(TestQBackendNode):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
