"""
TestQAudioDecoder asks each function of QAudioDecoder what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioDecoder, QAudioFormat

from tests.charon_test import CharonTest


class TestQAudioDecoder(CharonTest):
  """The functions of QAudioDecoder."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioDecoder()
    self.other = QAudioDecoder()

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QAudioDecoder::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_source_device(self) -> None:
    """What 'sourceDevice' answers."""
    one, other = self.one, self.other
    #  QIODevice *QAudioDecoder::sourceDevice() const
    self.assertIsNone(one.sourceDevice())
    self.assertIsNone(other.sourceDevice())

  def test_audio_format(self) -> None:
    """What 'audioFormat' answers."""
    one, other = self.one, self.other
    #  QAudioFormat QAudioDecoder::audioFormat() const
    given = one.audioFormat()
    self.assertIs(type(given), QAudioFormat)
    given = other.audioFormat()
    self.assertIs(type(given), QAudioFormat)

  def test_error(self) -> None:
    """What 'error' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::error(QAudioDecoder::Error error)
    self.assertEmits(
        one.error[QAudioDecoder.Error],
        (QAudioDecoder.Error.ResourceError,),
        (QAudioDecoder.Error.ResourceError,))
    self.assertEmits(
        other.error[QAudioDecoder.Error],
        (QAudioDecoder.Error.NotSupportedError,),
        (QAudioDecoder.Error.NotSupportedError,))

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::setSource(const QUrl &fileName)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_source_device(self) -> None:
    """What 'setSourceDevice' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::setSourceDevice(QIODevice *device)
    device = QBuffer()
    one.setSourceDevice(device)
    device2 = QBuffer()
    other.setSourceDevice(device2)

  def test_set_audio_format(self) -> None:
    """What 'setAudioFormat' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::setAudioFormat(const QAudioFormat &format)
    one.setAudioFormat(QAudioFormat())
    other.setAudioFormat(QAudioFormat())

  def test_made(self) -> None:
    """What a new QAudioDecoder answers."""
    #  QAudioDecoder::QAudioDecoder(QObject *parent)
    parent = QObject()
    made = QAudioDecoder(parent)
    parent2 = QObject()
    made = QAudioDecoder(parent2)
    made = QAudioDecoder()

  def test_buffer_available_changed(self) -> None:
    """What 'bufferAvailableChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::bufferAvailableChanged(bool a0)
    self.assertEmits(one.bufferAvailableChanged, (True,), (True,))
    self.assertEmits(other.bufferAvailableChanged, (False,), (False,))

  def test_buffer_ready(self) -> None:
    """What 'bufferReady' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::bufferReady()
    self.assertEmits(one.bufferReady, (), ())
    self.assertEmits(other.bufferReady, (), ())

  def test_finished(self) -> None:
    """What 'finished' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::finished()
    self.assertEmits(one.finished, (), ())
    self.assertEmits(other.finished, (), ())

  def test_is_decoding_changed(self) -> None:
    """What 'isDecodingChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::isDecodingChanged(bool a0)
    self.assertEmits(one.isDecodingChanged, (True,), (True,))
    self.assertEmits(other.isDecodingChanged, (False,), (False,))

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::sourceChanged()
    self.assertEmits(one.sourceChanged, (), ())
    self.assertEmits(other.sourceChanged, (), ())

  def test_position_changed(self) -> None:
    """What 'positionChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::positionChanged(qint64 position)
    self.assertEmits(one.positionChanged, (2,), (2,))
    self.assertEmits(other.positionChanged, (3,), (3,))

  def test_duration_changed(self) -> None:
    """What 'durationChanged' answers."""
    one, other = self.one, self.other
    #  void QAudioDecoder::durationChanged(qint64 duration)
    self.assertEmits(one.durationChanged, (2,), (2,))
    self.assertEmits(other.durationChanged, (3,), (3,))
