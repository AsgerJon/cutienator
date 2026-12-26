"""
TestQAudioOutput asks each function of QAudioOutput what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioDevice, QAudioOutput

from tests.charon_test import CharonTest


class TestQAudioOutput(CharonTest):
  """The functions of QAudioOutput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioOutput()
    self.other = QAudioOutput()

  def test_device(self) -> None:
    """What 'device' answers."""
    one, other = self.one, self.other
    #  QAudioDevice QAudioOutput::device() const
    given = one.device()
    self.assertIs(type(given), QAudioDevice)
    given = other.device()
    self.assertIs(type(given), QAudioDevice)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  float QAudioOutput::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_is_muted(self) -> None:
    """What 'isMuted' answers."""
    one, other = self.one, self.other
    #  bool QAudioOutput::isMuted() const
    self.assertAnswer(one.isMuted(), False)
    self.assertAnswer(other.isMuted(), False)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QAudioOutput::setVolume(float volume)
    one.setVolume(1.5)
    other.setVolume(0.25)
    self.assertAnswer(other.volume(), 0.25)

  def test_set_muted(self) -> None:
    """What 'setMuted' answers."""
    one, other = self.one, self.other
    #  void QAudioOutput::setMuted(bool muted)
    one.setMuted(True)
    self.assertAnswer(one.isMuted(), True)
    other.setMuted(False)

  def test_made(self) -> None:
    """What a new QAudioOutput answers."""
    #  QAudioOutput::QAudioOutput(QObject *parent)
    parent = QObject()
    made = QAudioOutput(parent)
    parent2 = QObject()
    made = QAudioOutput(parent2)
    made = QAudioOutput()

  def test_device_changed(self) -> None:
    """What 'deviceChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioOutput::deviceChanged()
    self.assertEmits(one.deviceChanged, (), ())
    self.assertEmits(other.deviceChanged, (), ())

  def test_volume_changed(self) -> None:
    """What 'volumeChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioOutput::volumeChanged(float volume)
    self.assertEmits(one.volumeChanged, (1.5,), (1.5,))
    self.assertEmits(other.volumeChanged, (0.25,), (0.25,))

  def test_muted_changed(self) -> None:
    """What 'mutedChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioOutput::mutedChanged(bool muted)
    self.assertEmits(one.mutedChanged, (True,), (True,))
    self.assertEmits(other.mutedChanged, (False,), (False,))
