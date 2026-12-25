"""
TestQClipBlendValue asks each function of QClipBlendValue what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QClipBlendValue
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

  def test_made(self) -> None:
    """What a new QClipBlendValue answers."""
    #  Qt3DAnimation::QClipBlendValue::QClipBlendValue(Qt3DCore::QNode
    #      *parent)
    parent = QNode()
    made = QClipBlendValue(parent)
    parent2 = QNode()
    made = QClipBlendValue(parent2)
    made = QClipBlendValue()
