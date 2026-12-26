"""
TestQOpcUaBrowsePathTarget asks each function of QOpcUaBrowsePathTarget what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUaBrowsePathTarget, QOpcUaExpandedNodeId

from tests.charon_test import CharonTest


class TestQOpcUaBrowsePathTarget(CharonTest):
  """The functions of QOpcUaBrowsePathTarget."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QOpcUaBrowsePathTarget()
    self.other = QOpcUaBrowsePathTarget()

  def test_target_id(self) -> None:
    """What 'targetId' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId QOpcUaBrowsePathTarget::targetId() const
    given = one.targetId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.targetId()
    self.assertIs(type(given), QOpcUaExpandedNodeId)

  def test_remaining_path_index(self) -> None:
    """What 'remainingPathIndex' answers."""
    one, other = self.one, self.other
    #  quint32 QOpcUaBrowsePathTarget::remainingPathIndex() const
    self.assertAnswer(one.remainingPathIndex(), 4294967295)
    self.assertAnswer(other.remainingPathIndex(), 4294967295)

  def test_is_fully_resolved(self) -> None:
    """What 'isFullyResolved' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaBrowsePathTarget::isFullyResolved() const
    self.assertAnswer(one.isFullyResolved(), True)
    self.assertAnswer(other.isFullyResolved(), True)

  def test_set_target_id(self) -> None:
    """What 'setTargetId' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowsePathTarget::setTargetId(const QOpcUaExpandedNodeId
    #      &targetId)
    one.setTargetId(QOpcUaExpandedNodeId('Hello World', 'abcdefgh', 2))
    other.setTargetId(QOpcUaExpandedNodeId())

  def test_set_remaining_path_index(self) -> None:
    """What 'setRemainingPathIndex' answers."""
    one, other = self.one, self.other
    #  void QOpcUaBrowsePathTarget::setRemainingPathIndex(quint32
    #      remainingPathIndex)
    one.setRemainingPathIndex(2)
    self.assertAnswer(one.remainingPathIndex(), 2)
    self.assertAnswer(one.isFullyResolved(), False)
    other.setRemainingPathIndex(3)
    self.assertAnswer(other.remainingPathIndex(), 3)
    self.assertAnswer(other.isFullyResolved(), False)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool QOpcUaBrowsePathTarget::operator==(const QOpcUaBrowsePathTarget
    #      &rhs) const
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QOpcUaBrowsePathTarget(), True)

  def test_made(self) -> None:
    """What a new QOpcUaBrowsePathTarget answers."""
    one, other = self.one, self.other
    #  QOpcUaBrowsePathTarget::QOpcUaBrowsePathTarget()
    made = QOpcUaBrowsePathTarget()
    #  QOpcUaBrowsePathTarget::QOpcUaBrowsePathTarget(const
    #      QOpcUaBrowsePathTarget &a0)
    made = QOpcUaBrowsePathTarget(other)
    made = QOpcUaBrowsePathTarget(one)

  def test_target_id_ref(self) -> None:
    """What 'targetIdRef' answers."""
    one, other = self.one, self.other
    #  QOpcUaExpandedNodeId &QOpcUaBrowsePathTarget::targetIdRef()
    given = one.targetIdRef()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
    given = other.targetIdRef()
    self.assertIs(type(given), QOpcUaExpandedNodeId)
