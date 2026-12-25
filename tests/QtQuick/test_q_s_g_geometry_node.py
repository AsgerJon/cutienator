"""
TestQSGGeometryNode asks each function of QSGGeometryNode what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtQuick import QSGGeometryNode

from tests.charon_test import CharonTest


class TestQSGGeometryNode(CharonTest):
  """The functions of QSGGeometryNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSGGeometryNode()
    self.other = QSGGeometryNode()

  def test_material(self) -> None:
    """What 'material' answers."""
    one, other = self.one, self.other
    #  QSGMaterial *QSGGeometryNode::material() const
    self.assertIsNone(one.material())
    self.assertIsNone(other.material())

  def test_opaque_material(self) -> None:
    """What 'opaqueMaterial' answers."""
    one, other = self.one, self.other
    #  QSGMaterial *QSGGeometryNode::opaqueMaterial() const
    self.assertIsNone(one.opaqueMaterial())
    self.assertIsNone(other.opaqueMaterial())

  def test_active_material(self) -> None:
    """What 'activeMaterial' answers."""
    one, other = self.one, self.other
    #  QSGMaterial *QSGGeometryNode::activeMaterial() const
    self.assertIsNone(one.activeMaterial())
    self.assertIsNone(other.activeMaterial())

  def test_render_order(self) -> None:
    """What 'renderOrder' answers."""
    one, other = self.one, self.other
    #  int QSGGeometryNode::renderOrder() const
    self.assertAnswer(one.renderOrder(), 0)
    self.assertAnswer(other.renderOrder(), 0)

  def test_inherited_opacity(self) -> None:
    """What 'inheritedOpacity' answers."""
    one, other = self.one, self.other
    #  qreal QSGGeometryNode::inheritedOpacity() const
    self.assertAnswer(one.inheritedOpacity(), 1.0)
    self.assertAnswer(other.inheritedOpacity(), 1.0)

  def test_set_render_order(self) -> None:
    """What 'setRenderOrder' answers."""
    one, other = self.one, self.other
    #  void QSGGeometryNode::setRenderOrder(int order)
    one.setRenderOrder(2)
    self.assertAnswer(one.renderOrder(), 2)
    other.setRenderOrder(3)
    self.assertAnswer(other.renderOrder(), 3)

  def test_set_inherited_opacity(self) -> None:
    """What 'setInheritedOpacity' answers."""
    one, other = self.one, self.other
    #  void QSGGeometryNode::setInheritedOpacity(qreal opacity)
    one.setInheritedOpacity(1.5)
    self.assertAnswer(one.inheritedOpacity(), 1.5)
    other.setInheritedOpacity(0.25)
    self.assertAnswer(other.inheritedOpacity(), 0.25)

  def test_made(self) -> None:
    """What a new QSGGeometryNode answers."""
    #  QSGGeometryNode::QSGGeometryNode()
    made = QSGGeometryNode()
