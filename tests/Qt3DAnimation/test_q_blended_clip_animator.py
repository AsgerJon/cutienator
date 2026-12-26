"""
TestQBlendedClipAnimator asks each function of QBlendedClipAnimator what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractClipBlendNode
from cutienator.Qt3DAnimation import QBlendedClipAnimator
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQBlendedClipAnimator(CharonTest):
  """The functions of QBlendedClipAnimator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QBlendedClipAnimator()
    self.other = QBlendedClipAnimator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QBlendedClipAnimator::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QBlendedClipAnimator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QBlendedClipAnimator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QBlendedClipAnimator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QBlendedClipAnimator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QBlendedClipAnimator::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_blend_tree(self) -> None:
    """What 'blendTree' answers."""
    one, other = self.one, self.other
    #  QAbstractClipBlendNode
    #      *Qt3DAnimation::QBlendedClipAnimator::blendTree() const
    self.assertIsNone(one.blendTree())
    self.assertIsNone(other.blendTree())

  def test_set_blend_tree(self) -> None:
    """What 'setBlendTree' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QBlendedClipAnimator::setBlendTree(
    #      QAbstractClipBlendNode *blendTree)
    blendTree = QAbstractClipBlendNode()
    one.setBlendTree(blendTree)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    blendTree2 = QAbstractClipBlendNode()
    other.setBlendTree(blendTree2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QBlendedClipAnimator answers."""
    #  Qt3DAnimation::QBlendedClipAnimator::QBlendedClipAnimator(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QBlendedClipAnimator(parent)
    parent2 = QNode()
    made = QBlendedClipAnimator(parent2)
    made = QBlendedClipAnimator()

  def test_blend_tree_changed(self) -> None:
    """What 'blendTreeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QBlendedClipAnimator::blendTreeChanged(
    #      QAbstractClipBlendNode *blendTree)
    blendTree = QAbstractClipBlendNode()
    self.assertEmits(one.blendTreeChanged, (blendTree,), (blendTree,))
    blendTree2 = QAbstractClipBlendNode()
    self.assertEmits(other.blendTreeChanged, (blendTree2,), (blendTree2,))
