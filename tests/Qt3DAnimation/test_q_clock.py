"""
TestQClock asks each function of QClock what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QClock
from cutienator.Qt3DCore import QNode
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQClock(CharonTest):
  """The functions of QClock."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QClock()
    self.other = QClock()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QClock::tr(const char *s, const char *c, int n)
    self.assertAnswer(QClock.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QClock.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QClock.tr('Hello World'), 'Hello World')
    self.assertAnswer(QClock.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QClock::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_playback_rate(self) -> None:
    """What 'playbackRate' answers."""
    one, other = self.one, self.other
    #  double Qt3DAnimation::QClock::playbackRate() const
    self.assertAnswer(one.playbackRate(), 1.0)
    self.assertAnswer(other.playbackRate(), 1.0)

  def test_set_playback_rate(self) -> None:
    """What 'setPlaybackRate' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClock::setPlaybackRate(double playbackRate)
    one.setPlaybackRate(1.5)
    self.assertAnswer(one.playbackRate(), 1.5)
    other.setPlaybackRate(0.25)
    self.assertAnswer(other.playbackRate(), 0.25)

  def test_made(self) -> None:
    """What a new QClock answers."""
    #  Qt3DAnimation::QClock::QClock(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QClock(parent)
    parent2 = QNode()
    made = QClock(parent2)
    made = QClock()

  def test_playback_rate_changed(self) -> None:
    """What 'playbackRateChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QClock::playbackRateChanged(double playbackRate)
    self.assertEmits(one.playbackRateChanged, (1.5,), (1.5,))
    self.assertEmits(other.playbackRateChanged, (0.25,), (0.25,))
