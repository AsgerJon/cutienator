"""
TestQAnimationClip asks each function of QAnimationClip what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationClip, QAnimationClipData
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationClip(CharonTest):
  """The functions of QAnimationClip."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationClip()
    self.other = QAnimationClip()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAnimationClip::tr(const char *s, const char
    #      *c, int n)
    self.assertAnswer(
        QAnimationClip.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnimationClip.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnimationClip.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnimationClip.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAnimationClip::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_clip_data(self) -> None:
    """What 'clipData' answers."""
    one, other = self.one, self.other
    #  Qt3DAnimation::QAnimationClipData
    #      Qt3DAnimation::QAnimationClip::clipData() const
    given = one.clipData()
    self.assertIs(type(given), QAnimationClipData)
    given = other.clipData()
    self.assertIs(type(given), QAnimationClipData)

  def test_set_clip_data(self) -> None:
    """What 'setClipData' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClip::setClipData(const
    #      Qt3DAnimation::QAnimationClipData &clipData)
    one.setClipData(QAnimationClipData())
    other.setClipData(QAnimationClipData())

  def test_made(self) -> None:
    """What a new QAnimationClip answers."""
    #  Qt3DAnimation::QAnimationClip::QAnimationClip(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAnimationClip(parent)
    parent2 = QNode()
    made = QAnimationClip(parent2)
    made = QAnimationClip()
