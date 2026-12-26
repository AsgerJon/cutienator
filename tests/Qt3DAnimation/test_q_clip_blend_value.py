"""
TestQClipBlendValue asks each function of QClipBlendValue what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationClip, QClipBlendValue
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQClipBlendValue(CharonTest):
  """The functions of QClipBlendValue."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QClipBlendValue()
    self.other = QClipBlendValue()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QClipBlendValue::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QClipBlendValue.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QClipBlendValue.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QClipBlendValue.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QClipBlendValue.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QClipBlendValue::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_clip(self) -> None:
    """What 'clip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractAnimationClip
    #      *Qt3DAnimation::QClipBlendValue::clip() const
    self.assertIsNone(one.clip())
    self.assertIsNone(other.clip())

  def test_set_clip(self) -> None:
    """What 'setClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClipBlendValue::setClip(Qt3DAnimation::QAbstractA
    #      nimationClip *clip)
    clip = QAnimationClip()
    one.setClip(clip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    clip2 = QAnimationClip()
    other.setClip(clip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QClipBlendValue answers."""
    #  Qt3DAnimation::QClipBlendValue::QClipBlendValue(Qt3DAnimation::QAbstra
    #      ctAnimationClip *clip, Qt3DCore::QNode *parent)
    clip3 = QAnimationClip()
    parent = QNode()
    made = QClipBlendValue(clip3, parent)
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)
    clip4 = QAnimationClip()
    parent2 = QNode()
    made = QClipBlendValue(clip4, parent2)
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)
    clip5 = QAnimationClip()
    made = QClipBlendValue(clip5)
    self.assertEqual(len(made.childNodes()), 1)
    self.assertEqual(len(made.children()), 1)
    #  Qt3DAnimation::QClipBlendValue::QClipBlendValue(Qt3DCore::QNode
    #      *parent)
    parent3 = QNode()
    made = QClipBlendValue(parent3)
    parent4 = QNode()
    made = QClipBlendValue(parent4)
    made = QClipBlendValue()

  def test_clip_changed(self) -> None:
    """What 'clipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClipBlendValue::clipChanged(Qt3DAnimation::QAbstr
    #      actAnimationClip *clip)
    clip = QAnimationClip()
    self.assertEmits(one.clipChanged, (clip,), (clip,))
    clip2 = QAnimationClip()
    self.assertEmits(other.clipChanged, (clip2,), (clip2,))
