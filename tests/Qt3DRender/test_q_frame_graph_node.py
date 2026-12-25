"""
TestQFrameGraphNode asks each function of QFrameGraphNode what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QFrameGraphNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQFrameGraphNode(CharonTest):
  """The functions of QFrameGraphNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFrameGraphNode()
    self.other = QFrameGraphNode()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QFrameGraphNode::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QFrameGraphNode.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QFrameGraphNode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QFrameGraphNode.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QFrameGraphNode.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QFrameGraphNode::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_parent_frame_graph_node(self) -> None:
    """What 'parentFrameGraphNode' answers."""
    one, other = self.one, self.other
    #  QFrameGraphNode *Qt3DRender::QFrameGraphNode::parentFrameGraphNode()
    #      const
    self.assertIsNone(one.parentFrameGraphNode())
    self.assertIsNone(other.parentFrameGraphNode())

  def test_made(self) -> None:
    """What a new QFrameGraphNode answers."""
    #  Qt3DRender::QFrameGraphNode::QFrameGraphNode(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QFrameGraphNode(parent)
    parent2 = QNode()
    made = QFrameGraphNode(parent2)
    made = QFrameGraphNode()
