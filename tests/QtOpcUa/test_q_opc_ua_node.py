"""
TestQOpcUaNode asks each function of QOpcUaNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtOpcUa import QOpcUa, QOpcUaNode

from tests.charon_test import CharonTest


class TestQOpcUaNode(CharonTest):
  """The functions of QOpcUaNode."""


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QOpcUaNode::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QOpcUaNode.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QOpcUaNode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QOpcUaNode.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QOpcUaNode.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_mandatory_base_attributes(self) -> None:
    """What 'mandatoryBaseAttributes' answers."""
    #  QOpcUa::NodeAttributes QOpcUaNode::mandatoryBaseAttributes()
    self.assertAnswer(
        QOpcUaNode.mandatoryBaseAttributes(),
        QOpcUa.NodeAttributes.NodeId |
        QOpcUa.NodeAttributes.NodeClass |
        QOpcUa.NodeAttributes.BrowseName |
        QOpcUa.NodeAttributes.DisplayName)

  def test_all_base_attributes(self) -> None:
    """What 'allBaseAttributes' answers."""
    #  QOpcUa::NodeAttributes QOpcUaNode::allBaseAttributes()
    self.assertAnswer(
        QOpcUaNode.allBaseAttributes(),
        QOpcUa.NodeAttributes.NodeId |
        QOpcUa.NodeAttributes.NodeClass |
        QOpcUa.NodeAttributes.BrowseName |
        QOpcUa.NodeAttributes.DisplayName |
        QOpcUa.NodeAttributes.Description |
        QOpcUa.NodeAttributes.WriteMask |
        QOpcUa.NodeAttributes.UserWriteMask |
        QOpcUa.NodeAttributes.RolePermissions |
        QOpcUa.NodeAttributes.UserRolePermissions |
        QOpcUa.NodeAttributes.AccessRestrictions)
