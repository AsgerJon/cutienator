"""
TestQAudioFormat asks each function of QAudioFormat what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioFormat

from tests.charon_test import CharonTest


class TestQAudioFormat(CharonTest):
  """The functions of QAudioFormat."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioFormat()
    self.other = QAudioFormat()

  def test_default_channel_config_for_channel_count(self) -> None:
    """What 'defaultChannelConfigForChannelCount' answers."""
    #  ChannelConfig QAudioFormat::defaultChannelConfigForChannelCount(int
    #      channelCount)
    self.assertAnswer(
        QAudioFormat.defaultChannelConfigForChannelCount(2),
        QAudioFormat.ChannelConfig.ChannelConfigStereo)
    self.assertAnswer(
        QAudioFormat.defaultChannelConfigForChannelCount(3),
        QAudioFormat.ChannelConfig.ChannelConfig2Dot1)

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QAudioFormat::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_sample_rate(self) -> None:
    """What 'sampleRate' answers."""
    one, other = self.one, self.other
    #  int QAudioFormat::sampleRate() const
    self.assertAnswer(one.sampleRate(), 0)
    self.assertAnswer(other.sampleRate(), 0)

  def test_channel_config(self) -> None:
    """What 'channelConfig' answers."""
    one, other = self.one, self.other
    #  ChannelConfig QAudioFormat::channelConfig() const
    self.assertAnswer(
        one.channelConfig(), QAudioFormat.ChannelConfig.ChannelConfigUnknown)
    self.assertAnswer(
        other.channelConfig(),
        QAudioFormat.ChannelConfig.ChannelConfigUnknown)

  def test_channel_count(self) -> None:
    """What 'channelCount' answers."""
    one, other = self.one, self.other
    #  int QAudioFormat::channelCount() const
    self.assertAnswer(one.channelCount(), 0)
    self.assertAnswer(other.channelCount(), 0)

  def test_channel_offset(self) -> None:
    """What 'channelOffset' answers."""
    one, other = self.one, self.other
    #  int QAudioFormat::channelOffset(AudioChannelPosition channel) const
    self.assertAnswer(
        one.channelOffset(QAudioFormat.AudioChannelPosition.FrontLeft), -1)
    self.assertAnswer(
        other.channelOffset(
            QAudioFormat.AudioChannelPosition.BottomFrontRight),
        -1)

  def test_sample_format(self) -> None:
    """What 'sampleFormat' answers."""
    one, other = self.one, self.other
    #  SampleFormat QAudioFormat::sampleFormat() const
    self.assertAnswer(one.sampleFormat(), QAudioFormat.SampleFormat.Unknown)
    self.assertAnswer(
        other.sampleFormat(), QAudioFormat.SampleFormat.Unknown)

  def test_bytes_for_duration(self) -> None:
    """What 'bytesForDuration' answers."""
    one, other = self.one, self.other
    #  qint32 QAudioFormat::bytesForDuration(qint64 microseconds) const
    self.assertAnswer(one.bytesForDuration(2), 0)
    self.assertAnswer(other.bytesForDuration(3), 0)

  def test_duration_for_bytes(self) -> None:
    """What 'durationForBytes' answers."""
    one, other = self.one, self.other
    #  qint64 QAudioFormat::durationForBytes(qint32 byteCount) const
    self.assertAnswer(one.durationForBytes(2), 0)
    self.assertAnswer(other.durationForBytes(3), 0)

  def test_bytes_for_frames(self) -> None:
    """What 'bytesForFrames' answers."""
    one, other = self.one, self.other
    #  qint32 QAudioFormat::bytesForFrames(qint32 frameCount) const
    self.assertAnswer(one.bytesForFrames(2), 0)
    self.assertAnswer(other.bytesForFrames(3), 0)

  def test_frames_for_bytes(self) -> None:
    """What 'framesForBytes' answers."""
    one, other = self.one, self.other
    #  qint32 QAudioFormat::framesForBytes(qint32 byteCount) const
    self.assertAnswer(one.framesForBytes(2), 0)
    self.assertAnswer(other.framesForBytes(3), 0)

  def test_frames_for_duration(self) -> None:
    """What 'framesForDuration' answers."""
    one, other = self.one, self.other
    #  qint32 QAudioFormat::framesForDuration(qint64 microseconds) const
    self.assertAnswer(one.framesForDuration(2), 0)
    self.assertAnswer(other.framesForDuration(3), 0)

  def test_duration_for_frames(self) -> None:
    """What 'durationForFrames' answers."""
    one, other = self.one, self.other
    #  qint64 QAudioFormat::durationForFrames(qint32 frameCount) const
    self.assertAnswer(one.durationForFrames(2), 0)
    self.assertAnswer(other.durationForFrames(3), 0)

  def test_bytes_per_frame(self) -> None:
    """What 'bytesPerFrame' answers."""
    one, other = self.one, self.other
    #  int QAudioFormat::bytesPerFrame() const
    self.assertAnswer(one.bytesPerFrame(), 0)
    self.assertAnswer(other.bytesPerFrame(), 0)

  def test_bytes_per_sample(self) -> None:
    """What 'bytesPerSample' answers."""
    one, other = self.one, self.other
    #  int QAudioFormat::bytesPerSample() const
    self.assertAnswer(one.bytesPerSample(), 0)
    self.assertAnswer(other.bytesPerSample(), 0)

  def test_set_sample_rate(self) -> None:
    """What 'setSampleRate' answers."""
    one, other = self.one, self.other
    #  void QAudioFormat::setSampleRate(int sampleRate)
    one.setSampleRate(2)
    self.assertAnswer(one.sampleRate(), 2)
    other.setSampleRate(3)
    self.assertAnswer(other.sampleRate(), 3)

  def test_set_channel_config(self) -> None:
    """What 'setChannelConfig' answers."""
    one, other = self.one, self.other
    #  void QAudioFormat::setChannelConfig(ChannelConfig config)
    one.setChannelConfig(QAudioFormat.ChannelConfig.ChannelConfigMono)
    self.assertAnswer(
        one.channelConfig(), QAudioFormat.ChannelConfig.ChannelConfigMono)
    self.assertAnswer(one.channelCount(), 1)
    other.setChannelConfig(
        QAudioFormat.ChannelConfig.ChannelConfigSurround7Dot1)
    self.assertAnswer(
        other.channelConfig(),
        QAudioFormat.ChannelConfig.ChannelConfigSurround7Dot1)
    self.assertAnswer(other.channelCount(), 8)

  def test_set_channel_count(self) -> None:
    """What 'setChannelCount' answers."""
    one, other = self.one, self.other
    #  void QAudioFormat::setChannelCount(int channelCount)
    one.setChannelCount(2)
    self.assertAnswer(one.channelCount(), 2)
    other.setChannelCount(3)
    self.assertAnswer(other.channelCount(), 3)

  def test_set_sample_format(self) -> None:
    """What 'setSampleFormat' answers."""
    one, other = self.one, self.other
    #  void QAudioFormat::setSampleFormat(SampleFormat f)
    one.setSampleFormat(QAudioFormat.SampleFormat.UInt8)
    self.assertAnswer(one.sampleFormat(), QAudioFormat.SampleFormat.UInt8)
    self.assertAnswer(one.bytesPerSample(), 1)
    other.setSampleFormat(QAudioFormat.SampleFormat.Float)
    self.assertAnswer(other.sampleFormat(), QAudioFormat.SampleFormat.Float)
    self.assertAnswer(other.bytesPerSample(), 4)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QAudioFormat &a, const QAudioFormat &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QAudioFormat(), True)

  def test_ne(self) -> None:
    """What 'operator!=' answers."""
    one, other = self.one, self.other
    #  bool operator!=(const QAudioFormat &a, const QAudioFormat &b)
    self.assertAnswer(one != other, False)
    self.assertAnswer(other != one, False)
    self.assertAnswer(one != one, False)
    self.assertAnswer(other != QAudioFormat(), False)

  def test_made(self) -> None:
    """What a new QAudioFormat answers."""
    one, other = self.one, self.other
    #  QAudioFormat::QAudioFormat()
    made = QAudioFormat()
    #  QAudioFormat::QAudioFormat(const QAudioFormat &other)
    made = QAudioFormat(other)
    made = QAudioFormat(one)
