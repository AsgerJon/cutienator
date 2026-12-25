"""
TestQSkeleton asks each function of QSkeleton what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QJoint, QNode, QSkeleton
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSkeleton(CharonTest):
  """The functions of QSkeleton."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSkeleton()
    self.other = QSkeleton()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::QSkeleton::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QSkeleton.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSkeleton.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSkeleton.tr('Hello World'), 'Hello World')
    self.assertAnswer(QSkeleton.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::QSkeleton::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_root_joint(self) -> None:
    """What 'rootJoint' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QJoint *Qt3DCore::QSkeleton::rootJoint() const
    self.assertIsNone(one.rootJoint())
    self.assertIsNone(other.rootJoint())

  def test_set_root_joint(self) -> None:
    """What 'setRootJoint' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::QSkeleton::setRootJoint(Qt3DCore::QJoint *rootJoint)
    rootJoint = QJoint()
    one.setRootJoint(rootJoint)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    rootJoint2 = QJoint()
    other.setRootJoint(rootJoint2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QSkeleton answers."""
    #  Qt3DCore::QSkeleton::QSkeleton(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSkeleton(parent)
    parent2 = QNode()
    made = QSkeleton(parent2)
    made = QSkeleton()
