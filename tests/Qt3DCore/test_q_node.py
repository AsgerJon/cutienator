"""
TestQNode asks each function of QNode what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQNode(CharonTest):
  """The functions of QNode."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QNode()
    self.other = QNode()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QNode::tr(const char *s, const char *c, int n)
    self.assertAnswer(QNode.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QNode.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QNode.tr('Hello World'), 'Hello World')
    self.assertAnswer(QNode.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QNode::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_parent_node(self) -> None:
    """What 'parentNode' answers."""
    one, other = self.one, self.other
    #  QNode *Qt3DCore::QNode::parentNode() const
    self.assertIsNone(one.parentNode())
    self.assertIsNone(other.parentNode())

  def test_notifications_blocked(self) -> None:
    """What 'notificationsBlocked' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QNode::notificationsBlocked() const
    self.assertAnswer(one.notificationsBlocked(), False)
    self.assertAnswer(other.notificationsBlocked(), False)

  def test_child_nodes(self) -> None:
    """What 'childNodes' answers."""
    one, other = self.one, self.other
    #  QNodeVector Qt3DCore::QNode::childNodes() const
    self.assertEqual(len(one.childNodes()), 0)
    self.assertEqual(len(other.childNodes()), 0)

  def test_is_enabled(self) -> None:
    """What 'isEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QNode::isEnabled() const
    self.assertAnswer(one.isEnabled(), True)
    self.assertAnswer(other.isEnabled(), True)

  def test_set_parent(self) -> None:
    """What 'setParent' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QNode::setParent(QNode *parent)
    parent = QNode()
    one.setParent(parent)
    parent2 = QNode()
    other.setParent(parent2)

  def test_set_enabled(self) -> None:
    """What 'setEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QNode::setEnabled(bool isEnabled)
    one.setEnabled(True)
    other.setEnabled(False)
    self.assertAnswer(other.isEnabled(), False)

  def test_made(self) -> None:
    """What a new QNode answers."""
    #  Qt3DCore::QNode::QNode(QNode *parent)
    parent = QNode()
    made = QNode(parent)
    parent2 = QNode()
    made = QNode(parent2)
    made = QNode()

  def test_block_notifications(self) -> None:
    """What 'blockNotifications' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QNode::blockNotifications(bool block)
    self.assertAnswer(one.blockNotifications(True), False)
    self.assertAnswer(one.notificationsBlocked(), True)
    self.assertAnswer(other.blockNotifications(False), False)
    self.assertAnswer(one.blockNotifications(True), True)
    self.assertAnswer(other.blockNotifications(False), False)

  def test_parent_changed(self) -> None:
    """What 'parentChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QNode::parentChanged(QObject *parent)
    parent = QObject()
    self.assertEmits(one.parentChanged, (parent,), (parent,))
    parent2 = QObject()
    self.assertEmits(other.parentChanged, (parent2,), (parent2,))

  def test_enabled_changed(self) -> None:
    """What 'enabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QNode::enabledChanged(bool enabled)
    self.assertEmits(one.enabledChanged, (True,), (True,))
    self.assertEmits(other.enabledChanged, (False,), (False,))

  def test_node_destroyed(self) -> None:
    """What 'nodeDestroyed' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QNode::nodeDestroyed()
    self.assertEmits(one.nodeDestroyed, (), ())
    self.assertEmits(other.nodeDestroyed, (), ())
