"""
TestQAudioSink asks each function of QAudioSink what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudio, QAudioFormat, QAudioSink

from tests.charon_test import CharonTest


class TestQAudioSink(CharonTest):
  """The functions of QAudioSink."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioSink()
    self.other = QAudioSink()

  def test_native_period_frame_count(self) -> None:
    """What 'nativePeriodFrameCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QAudioSink::nativePeriodFrameCount() const
    self.assertAnswer(one.nativePeriodFrameCount(), -1)
    self.assertAnswer(other.nativePeriodFrameCount(), -1)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  qreal QAudioSink::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_set_buffer_size(self) -> None:
    """What 'setBufferSize' answers."""
    one, other = self.one, self.other
    #  void QAudioSink::setBufferSize(qsizetype bytes)
    one.setBufferSize(2)
    other.setBufferSize(3)

  def test_set_buffer_frame_count(self) -> None:
    """What 'setBufferFrameCount' answers."""
    one, other = self.one, self.other
    #  void QAudioSink::setBufferFrameCount(qsizetype framesCount)
    one.setBufferFrameCount(2)
    other.setBufferFrameCount(3)

  def test_set_native_period_frame_count(self) -> None:
    """What 'setNativePeriodFrameCount' answers."""
    one, other = self.one, self.other
    #  void QAudioSink::setNativePeriodFrameCount(qsizetype frameCount)
    one.setNativePeriodFrameCount(2)
    other.setNativePeriodFrameCount(3)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QAudioSink::setVolume(qreal a0)
    one.setVolume(1.5)
    other.setVolume(0.25)

  def test_made(self) -> None:
    """What a new QAudioSink answers."""
    #  QAudioSink::QAudioSink(const QAudioFormat &format, QObject *parent)
    parent = QObject()
    made = QAudioSink(QAudioFormat(), parent)
    parent2 = QObject()
    made = QAudioSink(QAudioFormat(), parent2)
    made = QAudioSink()
    made = QAudioSink(QAudioFormat())

  def test_state_changed(self) -> None:
    """What 'stateChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioSink::stateChanged(QAudio::State state)
    self.assertEmits(
        one.stateChanged,
        (QAudio.State.SuspendedState,),
        (QAudio.State.SuspendedState,))
    self.assertEmits(
        other.stateChanged,
        (QAudio.State.IdleState,),
        (QAudio.State.IdleState,))
