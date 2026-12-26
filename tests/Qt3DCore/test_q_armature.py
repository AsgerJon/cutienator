"""
TestQArmature asks each function of QArmature what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QArmature, QNode, QSkeleton
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQArmature(CharonTest):
  """The functions of QArmature."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QArmature()
    self.other = QArmature()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QArmature::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QArmature.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QArmature.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QArmature.tr('Hello World'), 'Hello World')
    self.assertAnswer(QArmature.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QArmature::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_skeleton(self) -> None:
    """What 'skeleton' answers."""
    one, other = self.one, self.other
    #  QAbstractSkeleton *Qt3DCore::QArmature::skeleton() const
    self.assertIsNone(one.skeleton())
    self.assertIsNone(other.skeleton())

  def test_set_skeleton(self) -> None:
    """What 'setSkeleton' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QArmature::setSkeleton(Qt3DCore::QAbstractSkeleton
    #      *skeleton)
    skeleton = QSkeleton()
    one.setSkeleton(skeleton)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    skeleton2 = QSkeleton()
    other.setSkeleton(skeleton2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QArmature answers."""
    #  Qt3DCore::QArmature::QArmature(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QArmature(parent)
    parent2 = QNode()
    made = QArmature(parent2)
    made = QArmature()

  def test_skeleton_changed(self) -> None:
    """What 'skeletonChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QArmature::skeletonChanged(Qt3DCore::QAbstractSkeleton
    #      *skeleton)
    skeleton = QSkeleton()
    self.assertEmits(one.skeletonChanged, (skeleton,), (skeleton,))
    skeleton2 = QSkeleton()
    self.assertEmits(other.skeletonChanged, (skeleton2,), (skeleton2,))
