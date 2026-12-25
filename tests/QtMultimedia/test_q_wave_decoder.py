"""
TestQWaveDecoder asks each function of QWaveDecoder what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QBuffer, QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioFormat, QWaveDecoder

from tests.charon_test import CharonTest


class TestQWaveDecoder(CharonTest):
  """The functions of QWaveDecoder."""

  __needed_application__ = QGuiApplication


  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QWaveDecoder::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QWaveDecoder.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QWaveDecoder.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QWaveDecoder.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QWaveDecoder.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_header_length(self) -> None:
    """What 'headerLength' answers."""
    #  qint64 QWaveDecoder::headerLength()
    self.assertAnswer(QWaveDecoder.headerLength(), 44)

  def test_made(self) -> None:
    """What a new QWaveDecoder answers."""
    #  QWaveDecoder::QWaveDecoder(QIODevice *device, QObject *parent)
    device5 = QBuffer()
    parent = QObject()
    QWaveDecoder(device5, parent)
    device6 = QBuffer()
    parent2 = QObject()
    QWaveDecoder(device6, parent2)
    device7 = QBuffer()
    QWaveDecoder(device7)
    #  QWaveDecoder::QWaveDecoder(QIODevice *device, const QAudioFormat
    #      &format, QObject *parent)
    device8 = QBuffer()
    parent3 = QObject()
    QWaveDecoder(device8, QAudioFormat(), parent3)
    device9 = QBuffer()
    parent4 = QObject()
    QWaveDecoder(device9, QAudioFormat(), parent4)
    device10 = QBuffer()
    QWaveDecoder(device10, QAudioFormat())
