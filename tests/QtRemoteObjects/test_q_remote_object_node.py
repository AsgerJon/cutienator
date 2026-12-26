"""
TestQRemoteObjectNode asks each function of QRemoteObjectNode what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtRemoteObjects import QRemoteObjectNode

from tests.charon_test import CharonTest


class TestQRemoteObjectNode(CharonTest):
  """The functions of QRemoteObjectNode."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QRemoteObjectNode()
    self.other = QRemoteObjectNode()

  def test_registry_url(self) -> None:
    """What 'registryUrl' answers."""
    one, other = self.one, self.other
    #  QUrl QRemoteObjectNode::registryUrl() const
    self.assertAnswer(one.registryUrl(), QUrl())
    self.assertAnswer(other.registryUrl(), QUrl())

  def test_persisted_store(self) -> None:
    """What 'persistedStore' answers."""
    one, other = self.one, self.other
    #  QRemoteObjectAbstractPersistedStore
    #      *QRemoteObjectNode::persistedStore() const
    self.assertIsNone(one.persistedStore())
    self.assertIsNone(other.persistedStore())

  def test_heartbeat_interval(self) -> None:
    """What 'heartbeatInterval' answers."""
    one, other = self.one, self.other
    #  int QRemoteObjectNode::heartbeatInterval() const
    self.assertAnswer(one.heartbeatInterval(), 0)
    self.assertAnswer(other.heartbeatInterval(), 0)

  def test_set_registry_url(self) -> None:
    """What 'setRegistryUrl' answers."""
    one, other = self.one, self.other
    #  bool QRemoteObjectNode::setRegistryUrl(const QUrl &registryAddress)
    self.assertAnswer(
        one.setRegistryUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        True)
    self.assertAnswer(
        one.registryUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        other.setRegistryUrl(QUrl('file:///home/me/notes.txt')), True)
    self.assertAnswer(other.registryUrl(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(one.setRegistryUrl(QUrl('http://example.com/')), False)
    self.assertAnswer(
        other.setRegistryUrl(
            QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        False)

  def test_set_heartbeat_interval(self) -> None:
    """What 'setHeartbeatInterval' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectNode::setHeartbeatInterval(int interval)
    one.setHeartbeatInterval(2)
    self.assertAnswer(one.heartbeatInterval(), 2)
    other.setHeartbeatInterval(3)
    self.assertAnswer(other.heartbeatInterval(), 3)

  def test_made(self) -> None:
    """What a new QRemoteObjectNode answers."""
    #  QRemoteObjectNode::QRemoteObjectNode(QObject *parent)
    parent = QObject()
    made = QRemoteObjectNode(parent)
    parent2 = QObject()
    made = QRemoteObjectNode(parent2)
    made = QRemoteObjectNode()
    #  QRemoteObjectNode::QRemoteObjectNode(const QUrl &registryAddress,
    #      QObject *parent)
    parent3 = QObject()
    made = QRemoteObjectNode(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent3)
    self.assertAnswer(
        made.registryUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent4 = QObject()
    made = QRemoteObjectNode(QUrl('file:///home/me/notes.txt'), parent4)
    self.assertAnswer(made.registryUrl(), QUrl('file:///home/me/notes.txt'))
    made = QRemoteObjectNode(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.registryUrl(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_registry_url_changed(self) -> None:
    """What 'registryUrlChanged' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectNode::registryUrlChanged(const QUrl &registryUrl)
    self.assertEmits(
        one.registryUrlChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.registryUrlChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectNode::error(QRemoteObjectNode::ErrorCode errorCode)
    self.assertEmits(
        one.error,
        (QRemoteObjectNode.ErrorCode.RegistryNotAcquired,),
        (QRemoteObjectNode.ErrorCode.RegistryNotAcquired,))
    self.assertEmits(
        other.error,
        (QRemoteObjectNode.ErrorCode.SocketAccessError,),
        (QRemoteObjectNode.ErrorCode.SocketAccessError,))

  def test_heartbeat_interval_changed(self) -> None:
    """What 'heartbeatIntervalChanged' answers."""
    one, other = self.one, self.other
    #  void QRemoteObjectNode::heartbeatIntervalChanged(int
    #      heartbeatInterval)
    self.assertEmits(one.heartbeatIntervalChanged, (2,), (2,))
    self.assertEmits(other.heartbeatIntervalChanged, (3,), (3,))

class TestQRemoteObjectNodeOfQt(TestQRemoteObjectNode):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
