"""
TestQAbstractAnimationClip asks each function of QAbstractAnimationClip what
Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAbstractAnimationClip, QAnimationClip
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAbstractAnimationClip(CharonTest):
  """The functions of QAbstractAnimationClip."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationClip()
    self.other = QAnimationClip()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAbstractAnimationClip::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAbstractAnimationClip.tr('Hello World', 'abcdefgh', 2),
        'Hello World')
    self.assertAnswer(
        QAbstractAnimationClip.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(
        QAbstractAnimationClip.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAbstractAnimationClip.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAbstractAnimationClip::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  float Qt3DAnimation::QAbstractAnimationClip::duration() const
    self.assertAnswer(one.duration(), 0.0)
    self.assertAnswer(other.duration(), 0.0)

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAbstractAnimationClip::durationChanged(float
    #      duration)
    self.assertEmits(one.durationChanged, (1.5,), (1.5,))
    self.assertEmits(other.durationChanged, (0.25,), (0.25,))
