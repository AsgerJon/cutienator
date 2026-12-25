"""
TestQSkeletonLoader asks each function of QSkeletonLoader what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QJoint, QNode, QSkeletonLoader
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSkeletonLoader(CharonTest):
  """The functions of QSkeletonLoader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSkeletonLoader()
    self.other = QSkeletonLoader()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QSkeletonLoader::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QSkeletonLoader.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSkeletonLoader.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSkeletonLoader.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSkeletonLoader.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QSkeletonLoader::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DCore::QSkeletonLoader::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DCore::QSkeletonLoader::status() const
    self.assertAnswer(one.status(), QSkeletonLoader.Status.NotReady)
    self.assertAnswer(other.status(), QSkeletonLoader.Status.NotReady)

  def test_is_create_joints_enabled(self) -> None:
    """What 'isCreateJointsEnabled' answers."""
    one, other = self.one, self.other
    #  bool Qt3DCore::QSkeletonLoader::isCreateJointsEnabled() const
    self.assertAnswer(one.isCreateJointsEnabled(), False)
    self.assertAnswer(other.isCreateJointsEnabled(), False)

  def test_root_joint(self) -> None:
    """What 'rootJoint' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QJoint *Qt3DCore::QSkeletonLoader::rootJoint() const
    self.assertIsNone(one.rootJoint())
    self.assertIsNone(other.rootJoint())

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_create_joints_enabled(self) -> None:
    """What 'setCreateJointsEnabled' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::setCreateJointsEnabled(bool enabled)
    one.setCreateJointsEnabled(True)
    self.assertAnswer(one.isCreateJointsEnabled(), True)
    other.setCreateJointsEnabled(False)

  def test_made(self) -> None:
    """What a new QSkeletonLoader answers."""
    #  Qt3DCore::QSkeletonLoader::QSkeletonLoader(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSkeletonLoader(parent)
    parent2 = QNode()
    made = QSkeletonLoader(parent2)
    made = QSkeletonLoader()
    #  Qt3DCore::QSkeletonLoader::QSkeletonLoader(const QUrl &source,
    #      Qt3DCore::QNode *parent)
    parent3 = QNode()
    made = QSkeletonLoader(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent3)
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent4 = QNode()
    made = QSkeletonLoader(QUrl('file:///home/me/notes.txt'), parent4)
    self.assertAnswer(made.source(), QUrl('file:///home/me/notes.txt'))
    made = QSkeletonLoader(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::sourceChanged(const QUrl &source)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QSkeletonLoader.Status.Ready,),
        (QSkeletonLoader.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QSkeletonLoader.Status.Error,),
        (QSkeletonLoader.Status.Error,))

  def test_create_joints_enabled_changed(self) -> None:
    """What 'createJointsEnabledChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::createJointsEnabledChanged(bool
    #      createJointsEnabled)
    self.assertEmits(one.createJointsEnabledChanged, (True,), (True,))
    self.assertEmits(other.createJointsEnabledChanged, (False,), (False,))

  def test_root_joint_changed(self) -> None:
    """What 'rootJointChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeletonLoader::rootJointChanged(Qt3DCore::QJoint
    #      *rootJoint)
    rootJoint = QJoint()
    self.assertEmits(one.rootJointChanged, (rootJoint,), (rootJoint,))
    rootJoint2 = QJoint()
    self.assertEmits(other.rootJointChanged, (rootJoint2,), (rootJoint2,))
