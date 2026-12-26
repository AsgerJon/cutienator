"""
TestQSGNode asks each function of QSGNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGNode

from tests.charon_test import CharonTest


class TestQSGNode(CharonTest):
  """The functions of QSGNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGNode(QSGNode.NodeType.GeometryNodeType)
    self.other = QSGNode()

  def test_parent(self) -> None:
    """What 'parent' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::parent() const
    self.assertIsNone(one.parent())
    self.assertIsNone(other.parent())

  def test_child_count(self) -> None:
    """What 'childCount' answers."""
    one, other = self.one, self.other
    #  int QSGNode::childCount() const
    self.assertAnswer(one.childCount(), 0)
    self.assertAnswer(other.childCount(), 0)

  def test_child_at_index(self) -> None:
    """What 'childAtIndex' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::childAtIndex(int i) const
    self.assertIsNone(one.childAtIndex(2))
    self.assertIsNone(other.childAtIndex(3))

  def test_first_child(self) -> None:
    """What 'firstChild' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::firstChild() const
    self.assertIsNone(one.firstChild())
    self.assertIsNone(other.firstChild())

  def test_last_child(self) -> None:
    """What 'lastChild' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::lastChild() const
    self.assertIsNone(one.lastChild())
    self.assertIsNone(other.lastChild())

  def test_next_sibling(self) -> None:
    """What 'nextSibling' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::nextSibling() const
    self.assertIsNone(one.nextSibling())
    self.assertIsNone(other.nextSibling())

  def test_previous_sibling(self) -> None:
    """What 'previousSibling' answers."""
    one, other = self.one, self.other
    #  QSGNode *QSGNode::previousSibling() const
    self.assertIsNone(one.previousSibling())
    self.assertIsNone(other.previousSibling())

  def test_type(self) -> None:
    """What 'type' answers."""
    one, other = self.one, self.other
    #  NodeType QSGNode::type() const
    self.assertAnswer(one.type(), QSGNode.NodeType.GeometryNodeType)
    self.assertAnswer(other.type(), QSGNode.NodeType.BasicNodeType)

  def test_dirty_state(self) -> None:
    """What 'dirtyState' answers."""
    one, other = self.one, self.other
    #  DirtyState QSGNode::dirtyState() const
    self.assertAnswer(one.dirtyState(), QSGNode.DirtyState(0))
    self.assertAnswer(other.dirtyState(), QSGNode.DirtyState(0))

  def test_is_subtree_blocked(self) -> None:
    """What 'isSubtreeBlocked' answers."""
    one, other = self.one, self.other
    #  bool QSGNode::isSubtreeBlocked() const
    self.assertAnswer(one.isSubtreeBlocked(), False)
    self.assertAnswer(other.isSubtreeBlocked(), False)

  def test_flags(self) -> None:
    """What 'flags' answers."""
    one, other = self.one, self.other
    #  Flags QSGNode::flags() const
    self.assertAnswer(one.flags(), QSGNode.Flags.OwnedByParent)
    self.assertAnswer(other.flags(), QSGNode.Flags.OwnedByParent)

  def test_set_flag(self) -> None:
    """What 'setFlag' answers."""
    one, other = self.one, self.other
    #  void QSGNode::setFlag(Flag a0, bool a1)
    one.setFlag(QSGNode.Flag.OwnedByParent, True)
    other.setFlag(QSGNode.Flag.IsVisitableNode, False)
    one.setFlag(QSGNode.Flag.OwnedByParent)

  def test_set_flags(self) -> None:
    """What 'setFlags' answers."""
    one, other = self.one, self.other
    #  void QSGNode::setFlags(Flags a0, bool a1)
    one.setFlags(QSGNode.Flags.OwnedByParent, True)
    other.setFlags(QSGNode.Flags.IsVisitableNode, False)
    one.setFlags(QSGNode.Flags.OwnedByParent)

  def test_made(self) -> None:
    """What a new QSGNode answers."""
    #  QSGNode::QSGNode()
    made = QSGNode()
    self.assertAnswer(made.type(), QSGNode.NodeType.BasicNodeType)
    #  QSGNode::QSGNode(NodeType type)
    made = QSGNode(QSGNode.NodeType.GeometryNodeType)
    made = QSGNode(QSGNode.NodeType.RenderNodeType)
    self.assertAnswer(made.type(), QSGNode.NodeType.RenderNodeType)

  def test_remove_all_child_nodes(self) -> None:
    """What 'removeAllChildNodes' answers."""
    one, other = self.one, self.other
    #  void QSGNode::removeAllChildNodes()
    one.removeAllChildNodes()
    other.removeAllChildNodes()

  def test_clear_dirty(self) -> None:
    """What 'clearDirty' answers."""
    one, other = self.one, self.other
    #  void QSGNode::clearDirty()
    one.clearDirty()
    other.clearDirty()

  def test_mark_dirty(self) -> None:
    """What 'markDirty' answers."""
    one, other = self.one, self.other
    #  void QSGNode::markDirty(DirtyState bits)
    one.markDirty(QSGNode.DirtyState.DirtySubtreeBlocked)
    other.markDirty(QSGNode.DirtyState.DirtyPropagationMask)

  def test_preprocess(self) -> None:
    """What 'preprocess' answers."""
    one, other = self.one, self.other
    #  void QSGNode::preprocess()
    one.preprocess()
    other.preprocess()

class TestQSGNodeOfQt(TestQSGNode):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
