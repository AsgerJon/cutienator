"""
TestQAudioEngine asks each function of QAudioEngine what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioDevice
from cutienator.QtSpatialAudio import QAudioEngine

from tests.charon_test import CharonTest


class TestQAudioEngine(CharonTest):
  """The functions of QAudioEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioEngine()
    self.other = QAudioEngine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAudioEngine::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAudioEngine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QAudioEngine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAudioEngine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAudioEngine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAudioEngine::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_output_mode(self) -> None:
    """What 'outputMode' answers."""
    one, other = self.one, self.other
    #  OutputMode QAudioEngine::outputMode() const
    self.assertAnswer(one.outputMode(), QAudioEngine.OutputMode.Surround)
    self.assertAnswer(other.outputMode(), QAudioEngine.OutputMode.Surround)

  def test_sample_rate(self) -> None:
    """What 'sampleRate' answers."""
    one, other = self.one, self.other
    #  int QAudioEngine::sampleRate() const
    self.assertAnswer(one.sampleRate(), 44100)
    self.assertAnswer(other.sampleRate(), 44100)

  def test_output_device(self) -> None:
    """What 'outputDevice' answers."""
    one, other = self.one, self.other
    #  QAudioDevice QAudioEngine::outputDevice() const
    given = one.outputDevice()
    self.assertIs(type(given), QAudioDevice)
    given = other.outputDevice()
    self.assertIs(type(given), QAudioDevice)

  def test_master_volume(self) -> None:
    """What 'masterVolume' answers."""
    one, other = self.one, self.other
    #  float QAudioEngine::masterVolume() const
    self.assertAnswer(one.masterVolume(), 1.0)
    self.assertAnswer(other.masterVolume(), 1.0)

  def test_paused(self) -> None:
    """What 'paused' answers."""
    one, other = self.one, self.other
    #  bool QAudioEngine::paused() const
    self.assertAnswer(one.paused(), False)
    self.assertAnswer(other.paused(), False)

  def test_room_effects_enabled(self) -> None:
    """What 'roomEffectsEnabled' answers."""
    one, other = self.one, self.other
    #  bool QAudioEngine::roomEffectsEnabled() const
    self.assertAnswer(one.roomEffectsEnabled(), True)
    self.assertAnswer(other.roomEffectsEnabled(), True)

  def test_distance_scale(self) -> None:
    """What 'distanceScale' answers."""
    one, other = self.one, self.other
    #  float QAudioEngine::distanceScale() const
    self.assertAnswer(one.distanceScale(), 1.0)
    self.assertAnswer(other.distanceScale(), 1.0)

  def test_set_output_mode(self) -> None:
    """What 'setOutputMode' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::setOutputMode(OutputMode mode)
    one.setOutputMode(QAudioEngine.OutputMode.Stereo)
    self.assertAnswer(one.outputMode(), QAudioEngine.OutputMode.Stereo)
    other.setOutputMode(QAudioEngine.OutputMode.Headphone)
    self.assertAnswer(other.outputMode(), QAudioEngine.OutputMode.Headphone)

  def test_set_master_volume(self) -> None:
    """What 'setMasterVolume' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::setMasterVolume(float volume)
    one.setMasterVolume(1.5)
    self.assertAnswer(one.masterVolume(), 1.5)
    other.setMasterVolume(0.25)
    self.assertAnswer(other.masterVolume(), 0.25)

  def test_set_paused(self) -> None:
    """What 'setPaused' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::setPaused(bool paused)
    one.setPaused(True)
    self.assertAnswer(one.paused(), True)
    other.setPaused(False)

  def test_set_room_effects_enabled(self) -> None:
    """What 'setRoomEffectsEnabled' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::setRoomEffectsEnabled(bool enabled)
    one.setRoomEffectsEnabled(True)
    other.setRoomEffectsEnabled(False)
    self.assertAnswer(other.roomEffectsEnabled(), False)

  def test_set_distance_scale(self) -> None:
    """What 'setDistanceScale' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::setDistanceScale(float scale)
    one.setDistanceScale(1.5)
    self.assertAnswer(one.distanceScale(), 1.5)
    other.setDistanceScale(0.25)
    self.assertAnswer(other.distanceScale(), 0.25)

  def test_made(self) -> None:
    """What a new QAudioEngine answers."""
    #  QAudioEngine::QAudioEngine()
    made = QAudioEngine()
    #  QAudioEngine::QAudioEngine(QObject *parent)
    parent3 = QObject()
    made = QAudioEngine(parent3)
    parent4 = QObject()
    made = QAudioEngine(parent4)

  def test_output_mode_changed(self) -> None:
    """What 'outputModeChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::outputModeChanged()
    self.assertEmits(one.outputModeChanged, (), ())
    self.assertEmits(other.outputModeChanged, (), ())

  def test_output_device_changed(self) -> None:
    """What 'outputDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::outputDeviceChanged()
    self.assertEmits(one.outputDeviceChanged, (), ())
    self.assertEmits(other.outputDeviceChanged, (), ())

  def test_master_volume_changed(self) -> None:
    """What 'masterVolumeChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::masterVolumeChanged()
    self.assertEmits(one.masterVolumeChanged, (), ())
    self.assertEmits(other.masterVolumeChanged, (), ())

  def test_paused_changed(self) -> None:
    """What 'pausedChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::pausedChanged()
    self.assertEmits(one.pausedChanged, (), ())
    self.assertEmits(other.pausedChanged, (), ())

  def test_distance_scale_changed(self) -> None:
    """What 'distanceScaleChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::distanceScaleChanged()
    self.assertEmits(one.distanceScaleChanged, (), ())
    self.assertEmits(other.distanceScaleChanged, (), ())

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::stop()
    one.stop()
    other.stop()

  def test_pause(self) -> None:
    """What 'pause' answers."""
    one, other = self.one, self.other
    #  void QAudioEngine::pause()
    one.pause()
    self.assertAnswer(one.paused(), True)
    other.pause()
    self.assertAnswer(other.paused(), True)
