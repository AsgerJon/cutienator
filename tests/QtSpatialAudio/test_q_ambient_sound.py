"""
TestQAmbientSound asks each function of QAmbientSound what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtSpatialAudio import QAmbientSound, QAudioEngine

from tests.charon_test import CharonTest


class TestQAmbientSound(CharonTest):
  """The functions of QAmbientSound."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAmbientSound(QAudioEngine())
    self.other = QAmbientSound(QAudioEngine())

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAmbientSound::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAmbientSound.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAmbientSound.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAmbientSound.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAmbientSound.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAmbientSound::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QAmbientSound::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_loops(self) -> None:
    """What 'loops' answers."""
    one, other = self.one, self.other
    #  int QAmbientSound::loops() const
    self.assertAnswer(one.loops(), 1)
    self.assertAnswer(other.loops(), 1)

  def test_auto_play(self) -> None:
    """What 'autoPlay' answers."""
    one, other = self.one, self.other
    #  bool QAmbientSound::autoPlay() const
    self.assertAnswer(one.autoPlay(), True)
    self.assertAnswer(other.autoPlay(), True)

  def test_volume(self) -> None:
    """What 'volume' answers."""
    one, other = self.one, self.other
    #  float QAmbientSound::volume() const
    self.assertAnswer(one.volume(), 1.0)
    self.assertAnswer(other.volume(), 1.0)

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  QAudioEngine *QAmbientSound::engine() const
    self.assertIs(type(one.engine()), QAudioEngine)
    self.assertIs(type(other.engine()), QAudioEngine)

  def test_set_loops(self) -> None:
    """What 'setLoops' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::setLoops(int loops)
    one.setLoops(2)
    self.assertAnswer(one.loops(), 2)
    other.setLoops(3)
    self.assertAnswer(other.loops(), 3)

  def test_set_auto_play(self) -> None:
    """What 'setAutoPlay' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::setAutoPlay(bool autoPlay)
    one.setAutoPlay(True)
    other.setAutoPlay(False)
    self.assertAnswer(other.autoPlay(), False)

  def test_set_volume(self) -> None:
    """What 'setVolume' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::setVolume(float volume)
    one.setVolume(1.5)
    self.assertAnswer(one.volume(), 1.5)
    other.setVolume(0.25)
    self.assertAnswer(other.volume(), 0.25)

  def test_made(self) -> None:
    """What a new QAmbientSound answers."""
    #  QAmbientSound::QAmbientSound(QAudioEngine *engine)
    engine3 = QAudioEngine()
    made = QAmbientSound(engine3)
    engine4 = QAudioEngine()
    made = QAmbientSound(engine4)

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::sourceChanged()
    self.assertEmits(one.sourceChanged, (), ())
    self.assertEmits(other.sourceChanged, (), ())

  def test_loops_changed(self) -> None:
    """What 'loopsChanged' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::loopsChanged()
    self.assertEmits(one.loopsChanged, (), ())
    self.assertEmits(other.loopsChanged, (), ())

  def test_auto_play_changed(self) -> None:
    """What 'autoPlayChanged' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::autoPlayChanged()
    self.assertEmits(one.autoPlayChanged, (), ())
    self.assertEmits(other.autoPlayChanged, (), ())

  def test_volume_changed(self) -> None:
    """What 'volumeChanged' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::volumeChanged()
    self.assertEmits(one.volumeChanged, (), ())
    self.assertEmits(other.volumeChanged, (), ())

  def test_stop(self) -> None:
    """What 'stop' answers."""
    one, other = self.one, self.other
    #  void QAmbientSound::stop()
    one.stop()
    other.stop()
