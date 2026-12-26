"""
TestQPlaybackOptions asks each function of QPlaybackOptions what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QPlaybackOptions

from tests.charon_test import CharonTest


class TestQPlaybackOptions(CharonTest):
  """The functions of QPlaybackOptions."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QPlaybackOptions()
    self.other = QPlaybackOptions()

  def test_network_timeout(self) -> None:
    """What 'networkTimeout' answers."""
    one, other = self.one, self.other
    #  std::chrono::milliseconds QPlaybackOptions::networkTimeout() const
    self.assertAnswer(one.networkTimeout(), 20000)
    self.assertAnswer(other.networkTimeout(), 20000)

  def test_playback_intent(self) -> None:
    """What 'playbackIntent' answers."""
    one, other = self.one, self.other
    #  PlaybackIntent QPlaybackOptions::playbackIntent() const
    self.assertAnswer(
        one.playbackIntent(), QPlaybackOptions.PlaybackIntent.Playback)
    self.assertAnswer(
        other.playbackIntent(), QPlaybackOptions.PlaybackIntent.Playback)

  def test_probe_size(self) -> None:
    """What 'probeSize' answers."""
    one, other = self.one, self.other
    #  qsizetype QPlaybackOptions::probeSize() const
    self.assertAnswer(one.probeSize(), -1)
    self.assertAnswer(other.probeSize(), -1)

  def test_set_network_timeout(self) -> None:
    """What 'setNetworkTimeout' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::setNetworkTimeout(std::chrono::milliseconds
    #      timeout)
    one.setNetworkTimeout(2)
    self.assertAnswer(one.networkTimeout(), 2)
    other.setNetworkTimeout(3)
    self.assertAnswer(other.networkTimeout(), 3)

  def test_set_playback_intent(self) -> None:
    """What 'setPlaybackIntent' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::setPlaybackIntent(PlaybackIntent intent)
    one.setPlaybackIntent(
        QPlaybackOptions.PlaybackIntent.LowLatencyStreaming)
    self.assertAnswer(
        one.playbackIntent(),
        QPlaybackOptions.PlaybackIntent.LowLatencyStreaming)
    other.setPlaybackIntent(
        QPlaybackOptions.PlaybackIntent.LowLatencyStreaming)
    self.assertAnswer(
        other.playbackIntent(),
        QPlaybackOptions.PlaybackIntent.LowLatencyStreaming)

  def test_set_probe_size(self) -> None:
    """What 'setProbeSize' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::setProbeSize(qsizetype probeSizeBytes)
    one.setProbeSize(2)
    self.assertAnswer(one.probeSize(), 2)
    other.setProbeSize(3)
    self.assertAnswer(other.probeSize(), 3)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QPlaybackOptions(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QPlaybackOptions(), False)

  def test_lt(self) -> None:
    """What 'operator<' answers."""
    one, other = self.one, self.other
    #  bool operator<(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one < other, False)
    self.assertAnswer(other < one, False)
    self.assertAnswer(one < one, False)
    self.assertAnswer(other < QPlaybackOptions(), False)

  def test_gt(self) -> None:
    """What 'operator>' answers."""
    one, other = self.one, self.other
    #  bool operator>(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one > other, False)
    self.assertAnswer(other > one, False)
    self.assertAnswer(one > one, False)
    self.assertAnswer(other > QPlaybackOptions(), False)

  def test_le(self) -> None:
    """What 'operator<=' answers."""
    one, other = self.one, self.other
    #  bool operator<=(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one <= other, True)
    self.assertAnswer(other <= one, True)
    self.assertAnswer(one <= one, True)
    self.assertAnswer(other <= QPlaybackOptions(), True)

  def test_ge(self) -> None:
    """What 'operator>=' answers."""
    one, other = self.one, self.other
    #  bool operator>=(const QPlaybackOptions &lhs, const QPlaybackOptions
    #      &rhs)
    self.assertAnswer(one >= other, True)
    self.assertAnswer(other >= one, True)
    self.assertAnswer(one >= one, True)
    self.assertAnswer(other >= QPlaybackOptions(), True)

  def test_made(self) -> None:
    """What a new QPlaybackOptions answers."""
    one, other = self.one, self.other
    #  QPlaybackOptions::QPlaybackOptions()
    made = QPlaybackOptions()
    #  QPlaybackOptions::QPlaybackOptions(const QPlaybackOptions &a0)
    made = QPlaybackOptions(other)
    made = QPlaybackOptions(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::swap(QPlaybackOptions &other)
    one.swap(other)
    other.swap(one)

  def test_reset_network_timeout(self) -> None:
    """What 'resetNetworkTimeout' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::resetNetworkTimeout()
    one.resetNetworkTimeout()
    other.resetNetworkTimeout()

  def test_reset_playback_intent(self) -> None:
    """What 'resetPlaybackIntent' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::resetPlaybackIntent()
    one.resetPlaybackIntent()
    other.resetPlaybackIntent()

  def test_reset_probe_size(self) -> None:
    """What 'resetProbeSize' answers."""
    one, other = self.one, self.other
    #  void QPlaybackOptions::resetProbeSize()
    one.resetProbeSize()
    other.resetProbeSize()
