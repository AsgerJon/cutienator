"""
TestQChannel asks each function of QChannel what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QChannel
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQChannel(CharonTest):
  """The functions of QChannel."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QChannel()
    self.other = QChannel()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QChannel::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_joint_index(self) -> None:
    """What 'jointIndex' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QChannel::jointIndex() const
    self.assertAnswer(one.jointIndex(), -1)
    self.assertAnswer(other.jointIndex(), -1)

  def test_channel_component_count(self) -> None:
    """What 'channelComponentCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QChannel::channelComponentCount() const
    self.assertAnswer(one.channelComponentCount(), 0)
    self.assertAnswer(other.channelComponentCount(), 0)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannel::begin() const
    self.assertIsNone(one.begin())
    self.assertIsNone(other.begin())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannel::cbegin() const
    self.assertIsNone(one.cbegin())
    self.assertIsNone(other.cbegin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannel::end() const
    self.assertIsNone(one.end())
    self.assertIsNone(other.end())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QChannel::cend() const
    self.assertIsNone(one.cend())
    self.assertIsNone(other.cend())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannel::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_set_joint_index(self) -> None:
    """What 'setJointIndex' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannel::setJointIndex(int jointIndex)
    one.setJointIndex(2)
    self.assertAnswer(one.jointIndex(), 2)
    other.setJointIndex(3)
    self.assertAnswer(other.jointIndex(), 3)

  def test_made(self) -> None:
    """What a new QChannel answers."""
    #  Qt3DAnimation::QChannel::QChannel()
    made = QChannel()
    #  Qt3DAnimation::QChannel::QChannel(const QString &name)
    made = QChannel('Hello World')
    self.assertAnswer(made.name(), 'Hello World')
    made = QChannel('abcdefgh')
    self.assertAnswer(made.name(), 'abcdefgh')

  def test_clear_channel_components(self) -> None:
    """What 'clearChannelComponents' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QChannel::clearChannelComponents()
    one.clearChannelComponents()
    other.clearChannelComponents()
