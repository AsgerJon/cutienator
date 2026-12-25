"""
TestQAudioBufferInput asks each function of QAudioBufferInput what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioBuffer, QAudioBufferInput
from cutienator.QtMultimedia import QAudioFormat

from tests.charon_test import CharonTest


class TestQAudioBufferInput(CharonTest):
  """The functions of QAudioBufferInput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioBufferInput()
    self.other = QAudioBufferInput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAudioBufferInput::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAudioBufferInput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAudioBufferInput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAudioBufferInput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAudioBufferInput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAudioBufferInput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QAudioFormat QAudioBufferInput::format() const
    given = one.format()
    self.assertIs(type(given), QAudioFormat)
    given = other.format()
    self.assertIs(type(given), QAudioFormat)

  def test_capture_session(self) -> None:
    """What 'captureSession' answers."""
    one, other = self.one, self.other
    #  QMediaCaptureSession *QAudioBufferInput::captureSession() const
    self.assertIsNone(one.captureSession())
    self.assertIsNone(other.captureSession())

  def test_made(self) -> None:
    """What a new QAudioBufferInput answers."""
    #  QAudioBufferInput::QAudioBufferInput(QObject *parent)
    parent = QObject()
    made = QAudioBufferInput(parent)
    parent2 = QObject()
    made = QAudioBufferInput(parent2)
    made = QAudioBufferInput()
    #  QAudioBufferInput::QAudioBufferInput(const QAudioFormat &format,
    #      QObject *parent)
    parent3 = QObject()
    made = QAudioBufferInput(QAudioFormat(), parent3)
    parent4 = QObject()
    made = QAudioBufferInput(QAudioFormat(), parent4)
    made = QAudioBufferInput(QAudioFormat())

  def test_send_audio_buffer(self) -> None:
    """What 'sendAudioBuffer' answers."""
    one, other = self.one, self.other
    #  bool QAudioBufferInput::sendAudioBuffer(const QAudioBuffer
    #      &audioBuffer)
    self.assertAnswer(one.sendAudioBuffer(QAudioBuffer()), False)
    self.assertAnswer(other.sendAudioBuffer(QAudioBuffer()), False)
    self.assertAnswer(one.sendAudioBuffer(QAudioBuffer()), False)
    self.assertAnswer(other.sendAudioBuffer(QAudioBuffer()), False)

  def test_ready_to_send_audio_buffer(self) -> None:
    """What 'readyToSendAudioBuffer' answers."""
    one, other = self.one, self.other
    #  void QAudioBufferInput::readyToSendAudioBuffer()
    self.assertEmits(one.readyToSendAudioBuffer, (), ())
    self.assertEmits(other.readyToSendAudioBuffer, (), ())
