"""
TestQAdditiveClipBlend asks each function of QAdditiveClipBlend what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractClipBlendNode
from cutienator.Qt3DAnimation import QAdditiveClipBlend
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAdditiveClipBlend(CharonTest):
  """The functions of QAdditiveClipBlend."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAdditiveClipBlend()
    self.other = QAdditiveClipBlend()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAdditiveClipBlend::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAdditiveClipBlend.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAdditiveClipBlend.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAdditiveClipBlend.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAdditiveClipBlend.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAdditiveClipBlend::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_additive_factor(self) -> None:
    """What 'additiveFactor' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAdditiveClipBlend::additiveFactor() const
    self.assertAnswer(one.additiveFactor(), 0.0)
    self.assertAnswer(other.additiveFactor(), 0.0)

  def test_base_clip(self) -> None:
    """What 'baseClip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractClipBlendNode
    #      *Qt3DAnimation::QAdditiveClipBlend::baseClip() const
    self.assertIsNone(one.baseClip())
    self.assertIsNone(other.baseClip())

  def test_additive_clip(self) -> None:
    """What 'additiveClip' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAbstractClipBlendNode
    #      *Qt3DAnimation::QAdditiveClipBlend::additiveClip() const
    self.assertIsNone(one.additiveClip())
    self.assertIsNone(other.additiveClip())

  def test_set_additive_factor(self) -> None:
    """What 'setAdditiveFactor' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::setAdditiveFactor(float
    #      additiveFactor)
    one.setAdditiveFactor(1.5)
    self.assertAnswer(one.additiveFactor(), 1.5)
    other.setAdditiveFactor(0.25)
    self.assertAnswer(other.additiveFactor(), 0.25)

  def test_set_base_clip(self) -> None:
    """What 'setBaseClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::setBaseClip(Qt3DAnimation::QAb
    #      stractClipBlendNode *baseClip)
    baseClip = QAbstractClipBlendNode()
    one.setBaseClip(baseClip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    baseClip2 = QAbstractClipBlendNode()
    other.setBaseClip(baseClip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_set_additive_clip(self) -> None:
    """What 'setAdditiveClip' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::setAdditiveClip(
    #      Qt3DAnimation::QAbstractClipBlendNode *additiveClip)
    additiveClip = QAbstractClipBlendNode()
    one.setAdditiveClip(additiveClip)
    self.assertEqual(len(one.childNodes()), 1)
    self.assertEqual(len(one.children()), 1)
    additiveClip2 = QAbstractClipBlendNode()
    other.setAdditiveClip(additiveClip2)
    self.assertEqual(len(other.childNodes()), 1)
    self.assertEqual(len(other.children()), 1)

  def test_made(self) -> None:
    """What a new QAdditiveClipBlend answers."""
    #  Qt3DAnimation::QAdditiveClipBlend::QAdditiveClipBlend(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QAdditiveClipBlend(parent)
    parent2 = QNode()
    made = QAdditiveClipBlend(parent2)
    made = QAdditiveClipBlend()

  def test_additive_factor_changed(self) -> None:
    """What 'additiveFactorChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::additiveFactorChanged(float
    #      additiveFactor)
    self.assertEmits(one.additiveFactorChanged, (1.5,), (1.5,))
    self.assertEmits(other.additiveFactorChanged, (0.25,), (0.25,))

  def test_base_clip_changed(self) -> None:
    """What 'baseClipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::baseClipChanged(
    #      Qt3DAnimation::QAbstractClipBlendNode *baseClip)
    baseClip = QAbstractClipBlendNode()
    self.assertEmits(one.baseClipChanged, (baseClip,), (baseClip,))
    baseClip2 = QAbstractClipBlendNode()
    self.assertEmits(other.baseClipChanged, (baseClip2,), (baseClip2,))

  def test_additive_clip_changed(self) -> None:
    """What 'additiveClipChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAdditiveClipBlend::additiveClipChanged(
    #      Qt3DAnimation::QAbstractClipBlendNode *additiveClip)
    additiveClip = QAbstractClipBlendNode()
    self.assertEmits(
        one.additiveClipChanged, (additiveClip,), (additiveClip,))
    additiveClip2 = QAbstractClipBlendNode()
    self.assertEmits(
        other.additiveClipChanged, (additiveClip2,), (additiveClip2,))
