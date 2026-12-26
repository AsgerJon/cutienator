"""
TestQAudioBuffer asks each function of QAudioBuffer what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QByteArray
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioBuffer, QAudioFormat

from tests.charon_test import CharonTest


class TestQAudioBuffer(CharonTest):
  """The functions of QAudioBuffer."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioBuffer()
    self.other = QAudioBuffer()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QAudioBuffer::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QAudioFormat QAudioBuffer::format() const
    given = one.format()
    self.assertIs(type(given), QAudioFormat)
    given = other.format()
    self.assertIs(type(given), QAudioFormat)

  def test_frame_count(self) -> None:
    """What 'frameCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QAudioBuffer::frameCount() const
    self.assertAnswer(one.frameCount(), 0)
    self.assertAnswer(other.frameCount(), 0)

  def test_sample_count(self) -> None:
    """What 'sampleCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QAudioBuffer::sampleCount() const
    self.assertAnswer(one.sampleCount(), 0)
    self.assertAnswer(other.sampleCount(), 0)

  def test_byte_count(self) -> None:
    """What 'byteCount' answers."""
    one, other = self.one, self.other
    #  qsizetype QAudioBuffer::byteCount() const
    self.assertAnswer(one.byteCount(), 0)
    self.assertAnswer(other.byteCount(), 0)

  def test_duration(self) -> None:
    """What 'duration' answers."""
    one, other = self.one, self.other
    #  qint64 QAudioBuffer::duration() const
    self.assertAnswer(one.duration(), 0)
    self.assertAnswer(other.duration(), 0)

  def test_start_time(self) -> None:
    """What 'startTime' answers."""
    one, other = self.one, self.other
    #  qint64 QAudioBuffer::startTime() const
    self.assertAnswer(one.startTime(), -1)
    self.assertAnswer(other.startTime(), -1)

  def test_made(self) -> None:
    """What a new QAudioBuffer answers."""
    one, other = self.one, self.other
    #  QAudioBuffer::QAudioBuffer()
    made = QAudioBuffer()
    #  QAudioBuffer::QAudioBuffer(const QAudioBuffer &other)
    made = QAudioBuffer(other)
    made = QAudioBuffer(one)
    #  QAudioBuffer::QAudioBuffer(const QByteArray &data, const QAudioFormat
    #      &format, qint64 startTime)
    made = QAudioBuffer(QByteArray(b'Hello World'), QAudioFormat(), 2)
    made = QAudioBuffer(QByteArray(b'abcdefgh'), QAudioFormat(), 3)
    made = QAudioBuffer(QByteArray(b'Hello World'), QAudioFormat())
    #  QAudioBuffer::QAudioBuffer(int numFrames, const QAudioFormat &format,
    #      qint64 startTime)
    made = QAudioBuffer(2, QAudioFormat(), 2)
    made = QAudioBuffer(3, QAudioFormat(), 3)
    made = QAudioBuffer(2, QAudioFormat())

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QAudioBuffer::swap(QAudioBuffer &other)
    one.swap(other)
    other.swap(one)

  def test_detach(self) -> None:
    """What 'detach' answers."""
    one, other = self.one, self.other
    #  void QAudioBuffer::detach()
    one.detach()
    other.detach()
