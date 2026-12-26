"""
TestQFileInfo asks each function of QFileInfo what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QDir, QFileInfo

from tests.charon_test import CharonTest


class TestQFileInfo(CharonTest):
  """The functions of QFileInfo."""

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileInfo('a/b.txt')
    self.other = QFileInfo('c.tar.gz')

  def test_is_file(self) -> None:
    """What 'isFile' answers."""
    one, other = self.one, self.other
    #  bool QFileInfo::isFile() const
    self.assertAnswer(one.isFile(), False)
    self.assertAnswer(other.isFile(), False)

  def test_caching(self) -> None:
    """What 'caching' answers."""
    one, other = self.one, self.other
    #  bool QFileInfo::caching() const
    self.assertAnswer(one.caching(), True)
    self.assertAnswer(other.caching(), True)

  def test_set_file(self) -> None:
    """What 'setFile' answers."""
    one, other = self.one, self.other
    #  void QFileInfo::setFile(const QString &file)
    one.setFile('Hello World')
    other.setFile('abcdefgh')
    #  void QFileInfo::setFile(const QDir &dir, const QString &file)
    one.setFile(QDir('a/b'), 'Hello World')
    other.setFile(QDir('c'), 'abcdefgh')

  def test_set_caching(self) -> None:
    """What 'setCaching' answers."""
    one, other = self.one, self.other
    #  void QFileInfo::setCaching(bool on)
    one.setCaching(True)
    other.setCaching(False)
    self.assertAnswer(other.caching(), False)

  def test_made(self) -> None:
    """What a new QFileInfo answers."""
    one, other = self.one, self.other
    #  QFileInfo::QFileInfo()
    made = QFileInfo()
    #  QFileInfo::QFileInfo(const QString &file)
    made = QFileInfo('Hello World')
    made = QFileInfo('abcdefgh')
    #  QFileInfo::QFileInfo(const QDir &dir, const QString &file)
    made = QFileInfo(QDir('a/b'), 'Hello World')
    made = QFileInfo(QDir('c'), 'abcdefgh')
    #  QFileInfo::QFileInfo(const QFileInfo &fileinfo)
    made = QFileInfo(other)
    made = QFileInfo(one)
