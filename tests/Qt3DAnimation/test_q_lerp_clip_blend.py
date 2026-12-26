"""
TestQLerpClipBlend asks each function of QLerpClipBlend what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractClipBlendNode, QLerpClipBlend
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQLerpClipBlend(CharonTest):
  """The functions of QLerpClipBlend."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QLerpClipBlend()
    self.other = QLerpClipBlend()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QLerpClipBlend::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QLerpClipBlend.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QLerpClipBlend.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QLerpClipBlend.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QLerpClipBlend.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QLerpClipBlend::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_blend_factor(self) -> None:
    """What 'blendFactor' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QLerpClipBlend::blendFactor() const
    self.assertAnswer(one.blendFactor(), 0.0)
    self.assertAnswer(other.blendFactor(), 0.0)

  def test_start_clip(self) -> None:
    """What 'startClip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractClipBlendNode
    #      *Qt3DAnimation::QLerpClipBlend::startClip() const
    self.assertIsNone(one.startClip())
    self.assertIsNone(other.startClip())

  def test_end_clip(self) -> None:
    """What 'endClip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractClipBlendNode
    #      *Qt3DAnimation::QLerpClipBlend::endClip() const
    self.assertIsNone(one.endClip())
    self.assertIsNone(other.endClip())

  def test_set_blend_factor(self) -> None:
    """What 'setBlendFactor' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::setBlendFactor(float blendFactor)
    one.setBlendFactor(1.5)
    self.assertAnswer(one.blendFactor(), 1.5)
    other.setBlendFactor(0.25)
    self.assertAnswer(other.blendFactor(), 0.25)

  def test_set_start_clip(self) -> None:
    """What 'setStartClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::setStartClip(Qt3DAnimation::QAbstr
    #      actClipBlendNode *startClip)
    startClip = QAbstractClipBlendNode()
    one.setStartClip(startClip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    startClip2 = QAbstractClipBlendNode()
    other.setStartClip(startClip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_end_clip(self) -> None:
    """What 'setEndClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::setEndClip(Qt3DAnimation::QAbstrac
    #      tClipBlendNode *endClip)
    endClip = QAbstractClipBlendNode()
    one.setEndClip(endClip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    endClip2 = QAbstractClipBlendNode()
    other.setEndClip(endClip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QLerpClipBlend answers."""
    #  Qt3DAnimation::QLerpClipBlend::QLerpClipBlend(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QLerpClipBlend(parent)
    parent2 = QNode()
    made = QLerpClipBlend(parent2)
    made = QLerpClipBlend()

  def test_blend_factor_changed(self) -> None:
    """What 'blendFactorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::blendFactorChanged(float
    #      blendFactor)
    self.assertEmits(one.blendFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.blendFactorChanged, (0.25,), (0.25,))

  def test_start_clip_changed(self) -> None:
    """What 'startClipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::startClipChanged(Qt3DAnimation::QA
    #      bstractClipBlendNode *startClip)
    startClip = QAbstractClipBlendNode()
    self.assertEmits(one.startClipChanged, (startClip,), (startClip,))
    startClip2 = QAbstractClipBlendNode()
    self.assertEmits(other.startClipChanged, (startClip2,), (startClip2,))

  def test_end_clip_changed(self) -> None:
    """What 'endClipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QLerpClipBlend::endClipChanged(Qt3DAnimation::QAbs
    #      tractClipBlendNode *endClip)
    endClip = QAbstractClipBlendNode()
    self.assertEmits(one.endClipChanged, (endClip,), (endClip,))
    endClip2 = QAbstractClipBlendNode()
    self.assertEmits(other.endClipChanged, (endClip2,), (endClip2,))
