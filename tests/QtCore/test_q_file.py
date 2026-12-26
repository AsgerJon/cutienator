"""
TestQFile asks each function of QFile what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QFile, QObject

from tests.charon_test import CharonTest


class TestQFile(CharonTest):
  """The functions of QFile."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFile()
    self.other = QFile()

  def test_file_name(self) -> None:
    """What 'fileName' answers."""
    one, other = self.one, self.other
    #  QString QFile::fileName() const
    self.assertAnswer(one.fileName(), '')
    self.assertAnswer(other.fileName(), '')

  def test_set_file_name(self) -> None:
    """What 'setFileName' answers."""
    one, other = self.one, self.other
    #  void QFile::setFileName(const QString &name)
    one.setFileName('Hello World')
    self.assertAnswer(one.fileName(), 'Hello World')
    other.setFileName('abcdefgh')
    self.assertAnswer(other.fileName(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QFile answers."""
    #  QFile::QFile()
    made = QFile()
    #  QFile::QFile(const QString &name)
    made = QFile('Hello World')
    self.assertAnswer(made.fileName(), 'Hello World')
    made = QFile('abcdefgh')
    self.assertAnswer(made.fileName(), 'abcdefgh')
    #  QFile::QFile(QObject *parent)
    parent5 = QObject()
    made = QFile(parent5)
    parent6 = QObject()
    made = QFile(parent6)
    #  QFile::QFile(const QString &name, QObject *parent)
    parent7 = QObject()
    made = QFile('Hello World', parent7)
    self.assertAnswer(made.fileName(), 'Hello World')
    parent8 = QObject()
    made = QFile('abcdefgh', parent8)
    self.assertAnswer(made.fileName(), 'abcdefgh')

class TestQFileOfQt(TestQFile):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
