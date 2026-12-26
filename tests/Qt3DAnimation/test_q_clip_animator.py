"""
TestQClipAnimator asks each function of QClipAnimator what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationClip, QClipAnimator
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQClipAnimator(CharonTest):
  """The functions of QClipAnimator."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QClipAnimator()
    self.other = QClipAnimator()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QClipAnimator::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QClipAnimator.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QClipAnimator.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QClipAnimator.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QClipAnimator.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QClipAnimator::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_clip(self) -> None:
    """What 'clip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractAnimationClip
    #      *Qt3DAnimation::QClipAnimator::clip() const
    self.assertIsNone(one.clip())
    self.assertIsNone(other.clip())

  def test_set_clip(self) -> None:
    """What 'setClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClipAnimator::setClip(Qt3DAnimation::QAbstractAni
    #      mationClip *clip)
    clip = QAnimationClip()
    one.setClip(clip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    clip2 = QAnimationClip()
    other.setClip(clip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QClipAnimator answers."""
    #  Qt3DAnimation::QClipAnimator::QClipAnimator(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QClipAnimator(parent)
    parent2 = QNode()
    made = QClipAnimator(parent2)
    made = QClipAnimator()

  def test_clip_changed(self) -> None:
    """What 'clipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClipAnimator::clipChanged(Qt3DAnimation::QAbstrac
    #      tAnimationClip *clip)
    clip = QAnimationClip()
    self.assertEmits(one.clipChanged, (clip,), (clip,))
    clip2 = QAnimationClip()
    self.assertEmits(other.clipChanged, (clip2,), (clip2,))
