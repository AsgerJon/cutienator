"""
TestQSGBasicGeometryNode asks each function of QSGBasicGeometryNode what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication, QMatrix4x4
from cutienator.QtQuick import QSGBasicGeometryNode, QSGNode

from tests.charon_test import CharonTest


class TestQSGBasicGeometryNode(CharonTest):
  """The functions of QSGBasicGeometryNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGBasicGeometryNode(QSGNode.NodeType.GeometryNodeType)
    self.other = QSGBasicGeometryNode(QSGNode.NodeType.RenderNodeType)

  def test_geometry(self) -> None:
    """What 'geometry' answers."""
    one, other = self.one, self.other
    #  const QSGGeometry *QSGBasicGeometryNode::geometry() const
    self.assertIsNone(one.geometry())
    self.assertIsNone(other.geometry())

  def test_matrix(self) -> None:
    """What 'matrix' answers."""
    one, other = self.one, self.other
    #  const QMatrix4x4 *QSGBasicGeometryNode::matrix() const
    self.assertIsNone(one.matrix())
    self.assertIsNone(other.matrix())

  def test_clip_list(self) -> None:
    """What 'clipList' answers."""
    one, other = self.one, self.other
    #  const QSGClipNode *QSGBasicGeometryNode::clipList() const
    self.assertIsNone(one.clipList())
    self.assertIsNone(other.clipList())

  def test_set_renderer_matrix(self) -> None:
    """What 'setRendererMatrix' answers."""
    one, other = self.one, self.other
    #  void QSGBasicGeometryNode::setRendererMatrix(const QMatrix4x4 *m)
    one.setRendererMatrix(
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
    other.setRendererMatrix(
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
    """What a new QSGBasicGeometryNode answers."""
    #  QSGBasicGeometryNode::QSGBasicGeometryNode(NodeType type)
    made = QSGBasicGeometryNode(QSGNode.NodeType.GeometryNodeType)
    made = QSGBasicGeometryNode(QSGNode.NodeType.RenderNodeType)
    self.assertAnswer(made.type(), QSGNode.NodeType.RenderNodeType)
