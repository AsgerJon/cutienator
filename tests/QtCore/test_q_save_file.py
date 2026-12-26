"""
TestQSaveFile asks each function of QSaveFile what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QObject, QSaveFile

from tests.charon_test import CharonTest


class TestQSaveFile(CharonTest):
  """The functions of QSaveFile."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSaveFile()
    self.other = QSaveFile()

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QSaveFile::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_direct_write_fallback(self) -> None:
    """What 'directWriteFallback' answers."""
    one, other = self.one, self.other
    #  bool QSaveFile::directWriteFallback() const
    self.assertAnswer(one.directWriteFallback(), False)
    self.assertAnswer(other.directWriteFallback(), False)

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QSaveFile::setFileName(const QString &name)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_set_direct_write_fallback(self) -> None:
    """What 'setDirectWriteFallback' answers."""
    one, other = self.one, self.other
    #  void QSaveFile::setDirectWriteFallback(bool enabled)
    one.setDirectWriteFallback(True)
    self.assertAnswer(one.directWriteFallback(), True)
    other.setDirectWriteFallback(False)

  def test_made(self) -> None:
    """What a new QSaveFile answers."""
    #  QSaveFile::QSaveFile(QObject *parent)
    parent = QObject()
    made = QSaveFile(parent)
    parent2 = QObject()
    made = QSaveFile(parent2)
    made = QSaveFile()
    #  QSaveFile::QSaveFile(const QString &name, QObject *parent)
    parent3 = QObject()
    made = QSaveFile('Hello World', parent3)
    self.assertAnswer(made.fileName(), 'Hello World')
    parent4 = QObject()
    made = QSaveFile('abcdefgh', parent4)
    self.assertAnswer(made.fileName(), 'abcdefgh')
    made = QSaveFile('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')

class TestQSaveFileOfQt(TestQSaveFile):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
