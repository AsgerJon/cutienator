"""
TestQSkeletonMapping asks each function of QSkeletonMapping what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QSkeletonMapping
from cutienator.Qt3DCore import QNode, QSkeleton
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSkeletonMapping(CharonTest):
  """The functions of QSkeletonMapping."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSkeletonMapping()
    self.other = QSkeletonMapping()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QSkeletonMapping::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QSkeletonMapping.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QSkeletonMapping.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSkeletonMapping.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSkeletonMapping.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QSkeletonMapping::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_skeleton(self) -> None:
    """What 'skeleton' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QAbstractSkeleton
    #      *Qt3DAnimation::QSkeletonMapping::skeleton() const
    self.assertIsNone(one.skeleton())
    self.assertIsNone(other.skeleton())

  def test_set_skeleton(self) -> None:
    """What 'setSkeleton' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QSkeletonMapping::setSkeleton(Qt3DCore::QAbstractS
    #      keleton *skeleton)
    skeleton = QSkeleton()
    one.setSkeleton(skeleton)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    skeleton2 = QSkeleton()
    other.setSkeleton(skeleton2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QSkeletonMapping answers."""
    #  Qt3DAnimation::QSkeletonMapping::QSkeletonMapping(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QSkeletonMapping(parent)
    parent2 = QNode()
    made = QSkeletonMapping(parent2)
    made = QSkeletonMapping()

  def test_skeleton_changed(self) -> None:
    """What 'skeletonChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QSkeletonMapping::skeletonChanged(Qt3DCore::QAbstr
    #      actSkeleton *skeleton)
    skeleton = QSkeleton()
    self.assertEmits(one.skeletonChanged, (skeleton,), (skeleton,))
    skeleton2 = QSkeleton()
    self.assertEmits(other.skeletonChanged, (skeleton2,), (skeleton2,))
