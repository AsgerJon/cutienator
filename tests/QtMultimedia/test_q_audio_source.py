"""
TestQAudioSource asks each function of QAudioSource what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudio, QAudioFormat, QAudioSource

from tests.charon_test import CharonTest


class TestQAudioSource(CharonTest):
  """The functions of QAudioSource."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioSource()
    self.other = QAudioSource()

  def test_native_period_frame_count(self) -> None:
    """What 'nativePeriodFrameCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QAudioSource::nativePeriodFrameCount() const
    self.assertAnswer(one.nativePeriodFrameCount(), -1)
    self.assertAnswer(other.nativePeriodFrameCount(), -1)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  qreal QAudioSource::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_set_buffer_size(self) -> None:
    """What 'setBufferSize' answers."""
    one, other = self.one, self.other
    #  void QAudioSource::setBufferSize(qsizetype bytes)
    one.setBufferSize(2)
    other.setBufferSize(3)

  def test_set_buffer_frame_count(self) -> None:
    """What 'setBufferFrameCount' answers."""
    one, other = self.one, self.other
    #  void QAudioSource::setBufferFrameCount(qsizetype frames)
    one.setBufferFrameCount(2)
    other.setBufferFrameCount(3)

  def test_set_native_period_frame_count(self) -> None:
    """What 'setNativePeriodFrameCount' answers."""
    one, other = self.one, self.other
    #  void QAudioSource::setNativePeriodFrameCount(qsizetype frameCount)
    one.setNativePeriodFrameCount(2)
    other.setNativePeriodFrameCount(3)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QAudioSource::setVolume(qreal volume)
    one.setVolume(1.5)
    other.setVolume(0.25)

  def test_made(self) -> None:
    """What a new QAudioSource answers."""
    #  QAudioSource::QAudioSource(const QAudioFormat &format, QObject
    #      *parent)
    parent = QObject()
    made = QAudioSource(QAudioFormat(), parent)
    parent2 = QObject()
    made = QAudioSource(QAudioFormat(), parent2)
    made = QAudioSource()
    made = QAudioSource(QAudioFormat())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioSource::stateChanged(QAudio::State state)
    self.assertEmits(
        one.stateChanged,
        (QAudio.State.SuspendedState,),
        (QAudio.State.SuspendedState,))
    self.assertEmits(
        other.stateChanged,
        (QAudio.State.IdleState,),
        (QAudio.State.IdleState,))
