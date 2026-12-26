"""
TestQSoundEffect asks each function of QSoundEffect what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QSoundEffect

from tests.charon_test import CharonTest


class TestQSoundEffect(CharonTest):
  """The functions of QSoundEffect."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSoundEffect()
    self.other = QSoundEffect()

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QSoundEffect::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_loop_count(self) -> None:
    """What 'loopCount' answers."""
    one, other = self.one, self.other
    #  int QSoundEffect::loopCount() const
    self.assertAnswer(one.loopCount(), 1)
    self.assertAnswer(other.loopCount(), 1)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  float QSoundEffect::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_is_muted(self) -> None:
    """What 'isMuted' answers."""
    one, other = self.one, self.other
    #  bool QSoundEffect::isMuted() const
    self.assertAnswer(one.isMuted(), False)
    self.assertAnswer(other.isMuted(), False)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::setSource(const QUrl &url)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_loop_count(self) -> None:
    """What 'setLoopCount' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::setLoopCount(int loopCount)
    one.setLoopCount(2)
    self.assertAnswer(one.loopCount(), 2)
    other.setLoopCount(3)
    self.assertAnswer(other.loopCount(), 3)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::setVolume(float volume)
    one.setVolume(1.5)
    self.assertAnswer(one.volume(), 1.5)
    other.setVolume(0.25)
    self.assertAnswer(other.volume(), 0.25)

  def test_set_muted(self) -> None:
    """What 'setMuted' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::setMuted(bool muted)
    one.setMuted(True)
    self.assertAnswer(one.isMuted(), True)
    other.setMuted(False)

  def test_made(self) -> None:
    """What a new QSoundEffect answers."""
    #  QSoundEffect::QSoundEffect(QObject *parent)
    parent = QObject()
    made = QSoundEffect(parent)
    parent2 = QObject()
    made = QSoundEffect(parent2)
    made = QSoundEffect()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::sourceChanged()
    self.assertEmits(one.sourceChanged, (), ())
    self.assertEmits(other.sourceChanged, (), ())

  def test_loop_count_changed(self) -> None:
    """What 'loopCountChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::loopCountChanged()
    self.assertEmits(one.loopCountChanged, (), ())
    self.assertEmits(other.loopCountChanged, (), ())

  def test_loops_remaining_changed(self) -> None:
    """What 'loopsRemainingChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::loopsRemainingChanged()
    self.assertEmits(one.loopsRemainingChanged, (), ())
    self.assertEmits(other.loopsRemainingChanged, (), ())

  def test_volume_changed(self) -> None:
    """What 'volumeChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::volumeChanged()
    self.assertEmits(one.volumeChanged, (), ())
    self.assertEmits(other.volumeChanged, (), ())

  def test_muted_changed(self) -> None:
    """What 'mutedChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::mutedChanged()
    self.assertEmits(one.mutedChanged, (), ())
    self.assertEmits(other.mutedChanged, (), ())

  def test_loaded_changed(self) -> None:
    """What 'loadedChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::loadedChanged()
    self.assertEmits(one.loadedChanged, (), ())
    self.assertEmits(other.loadedChanged, (), ())

  def test_playing_changed(self) -> None:
    """What 'playingChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::playingChanged()
    self.assertEmits(one.playingChanged, (), ())
    self.assertEmits(other.playingChanged, (), ())

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::statusChanged()
    self.assertEmits(one.statusChanged, (), ())
    self.assertEmits(other.statusChanged, (), ())

  def test_audio_device_changed(self) -> None:
    """What 'audioDeviceChanged' answers."""
    one, other = self.one, self.other
    #  void QSoundEffect::audioDeviceChanged()
    self.assertEmits(one.audioDeviceChanged, (), ())
    self.assertEmits(other.audioDeviceChanged, (), ())
