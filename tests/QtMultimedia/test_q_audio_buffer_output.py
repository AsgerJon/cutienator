"""
TestQAudioBufferOutput asks each function of QAudioBufferOutput what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject
from cutienator.QtGui import QGuiApplication
from cutienator.QtMultimedia import QAudioBufferOutput, QAudioFormat

from tests.charon_test import CharonTest


class TestQAudioBufferOutput(CharonTest):
  """The functions of QAudioBufferOutput."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAudioBufferOutput()
    self.other = QAudioBufferOutput()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString QAudioBufferOutput::tr(const char *s, const char *c, int n)
    self.assertAnswer(
        QAudioBufferOutput.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAudioBufferOutput.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAudioBufferOutput.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAudioBufferOutput.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *QAudioBufferOutput::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QAudioFormat QAudioBufferOutput::format() const
    given = one.format()
    self.assertIs(type(given), QAudioFormat)
    given = other.format()
    self.assertIs(type(given), QAudioFormat)

  def test_made(self) -> None:
    """What a new QAudioBufferOutput answers."""
    #  QAudioBufferOutput::QAudioBufferOutput(QObject *parent)
    parent = QObject()
    made = QAudioBufferOutput(parent)
    parent2 = QObject()
    made = QAudioBufferOutput(parent2)
    made = QAudioBufferOutput()
    #  QAudioBufferOutput::QAudioBufferOutput(const QAudioFormat &format,
    #      QObject *parent)
    parent3 = QObject()
    made = QAudioBufferOutput(QAudioFormat(), parent3)
    parent4 = QObject()
    made = QAudioBufferOutput(QAudioFormat(), parent4)
    made = QAudioBufferOutput(QAudioFormat())
