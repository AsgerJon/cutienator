"""
TestQChannelComponent asks each function of QChannelComponent what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QChannelComponent
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQChannelComponent(CharonTest):
  """The functions of QChannelComponent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChannelComponent()
    self.other = QChannelComponent()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QChannelComponent::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_key_frame_count(self) -> None:
    """What 'keyFrameCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QChannelComponent::keyFrameCount() const
    self.assertAnswer(one.keyFrameCount(), 0)
    self.assertAnswer(other.keyFrameCount(), 0)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannelComponent::begin() const
    self.assertIsNone(one.begin())
    self.assertIsNone(other.begin())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannelComponent::cbegin() const
    self.assertIsNone(one.cbegin())
    self.assertIsNone(other.cbegin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannelComponent::end() const
    self.assertIsNone(one.end())
    self.assertIsNone(other.end())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannelComponent::cend() const
    self.assertIsNone(one.cend())
    self.assertIsNone(other.cend())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelComponent::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QChannelComponent answers."""
    #  Qt3DAnimation::QChannelComponent::QChannelComponent()
    made = QChannelComponent()
    #  Qt3DAnimation::QChannelComponent::QChannelComponent(const QString
    #      &name)
    made = QChannelComponent('Hello World')
    self.assertAnswer(made.name(), 'Hello World')
    made = QChannelComponent('abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')

  def test_clear_key_frames(self) -> None:
    """What 'clearKeyFrames' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannelComponent::clearKeyFrames()
    one.clearKeyFrames()
    other.clearKeyFrames()
