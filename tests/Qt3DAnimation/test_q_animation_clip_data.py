"""
TestQAnimationClipData asks each function of QAnimationClipData what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationClipData, QChannel
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationClipData(CharonTest):
  """The functions of QAnimationClipData."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationClipData()
    self.other = QAnimationClipData()

  def test_name(self) -> None:
    """What 'name' answers."""
    one, other = self.one, self.other
    #  QString Qt3DAnimation::QAnimationClipData::name() const
    self.assertAnswer(one.name(), '')
    self.assertAnswer(other.name(), '')

  def test_channel_count(self) -> None:
    """What 'channelCount' answers."""
    one, other = self.one, self.other
    #  int Qt3DAnimation::QAnimationClipData::channelCount() const
    self.assertAnswer(one.channelCount(), 0)
    self.assertAnswer(other.channelCount(), 0)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool Qt3DAnimation::QAnimationClipData::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_begin(self) -> None:
    """What 'begin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QAnimationClipData::begin() const
    self.assertIsNone(one.begin())
    self.assertIsNone(other.begin())

  def test_cbegin(self) -> None:
    """What 'cbegin' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QAnimationClipData::cbegin() const
    self.assertIsNone(one.cbegin())
    self.assertIsNone(other.cbegin())

  def test_end(self) -> None:
    """What 'end' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QAnimationClipData::end() const
    self.assertIsNone(one.end())
    self.assertIsNone(other.end())

  def test_cend(self) -> None:
    """What 'cend' answers."""
    one, other = self.one, self.other
    #  const_iterator Qt3DAnimation::QAnimationClipData::cend() const
    self.assertIsNone(one.cend())
    self.assertIsNone(other.cend())

  def test_set_name(self) -> None:
    """What 'setName' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClipData::setName(const QString &name)
    one.setName('Hello World')
    self.assertAnswer(one.name(), 'Hello World')
    other.setName('abcdefgh')
    self.assertAnswer(other.name(), 'abcdefgh')

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QAnimationClipData &a0, const QAnimationClipData
    #      &a1)
    self.assertAnswer(one == QAnimationClipData(), True)
    self.assertAnswer(other == QAnimationClipData(), True)
    self.assertAnswer(one == QAnimationClipData(), True)
    self.assertAnswer(other == QAnimationClipData(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QAnimationClipData &a0, const QAnimationClipData
    #      &a1)
    self.assertAnswer(one != QAnimationClipData(), False)
    self.assertAnswer(other != QAnimationClipData(), False)
    self.assertAnswer(one != QAnimationClipData(), False)
    self.assertAnswer(other != QAnimationClipData(), False)

  def test_made(self) -> None:
    """What a new QAnimationClipData answers."""
    #  Qt3DAnimation::QAnimationClipData::QAnimationClipData()
    made = QAnimationClipData()
    #  Qt3DAnimation::QAnimationClipData::QAnimationClipData(const
    #      QAnimationClipData &a0)
    made = QAnimationClipData(QAnimationClipData())
    made = QAnimationClipData(QAnimationClipData())

  def test_append_channel(self) -> None:
    """What 'appendChannel' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClipData::appendChannel(const QChannel
    #      &c)
    one.appendChannel(QChannel('Hello World'))
    self.assertAnswer(one.channelCount(), 1)
    self.assertAnswer(one.isValid(), True)
    other.appendChannel(QChannel())
    self.assertAnswer(other.channelCount(), 1)
    self.assertAnswer(other.isValid(), True)

  def test_clear_channels(self) -> None:
    """What 'clearChannels' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClipData::clearChannels()
    one.clearChannels()
    other.clearChannels()
