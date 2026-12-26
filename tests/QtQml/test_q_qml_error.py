"""
TestQQmlError asks each function of QQmlError what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QUrl, QtMsgType
from cutienator.QtQml import QQmlError

from tests.charon_test import CharonTest


class TestQQmlError(CharonTest):
  """The functions of QQmlError."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlError()
    self.other = QQmlError()

  def test_is_valid(self) -> None:
    """What 'isValid' answers."""
    one, other = self.one, self.other
    #  bool QQmlError::isValid() const
    self.assertAnswer(one.isValid(), False)
    self.assertAnswer(other.isValid(), False)

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QQmlError::url() const
    self.assertAnswer(one.url(), QUrl())
    self.assertAnswer(other.url(), QUrl())

  def test_description(self) -> None:
    """What 'description' answers."""
    one, other = self.one, self.other
    #  QString QQmlError::description() const
    self.assertAnswer(one.description(), '')
    self.assertAnswer(other.description(), '')

  def test_line(self) -> None:
    """What 'line' answers."""
    one, other = self.one, self.other
    #  int QQmlError::line() const
    self.assertAnswer(one.line(), -1)
    self.assertAnswer(other.line(), -1)

  def test_column(self) -> None:
    """What 'column' answers."""
    one, other = self.one, self.other
    #  int QQmlError::column() const
    self.assertAnswer(one.column(), -1)
    self.assertAnswer(other.column(), -1)

  def test_object(self) -> None:
    """What 'object' answers."""
    one, other = self.one, self.other
    #  QObject *QQmlError::object() const
    self.assertIsNone(one.object())
    self.assertIsNone(other.object())

  def test_message_type(self) -> None:
    """What 'messageType' answers."""
    one, other = self.one, self.other
    #  QtMsgType QQmlError::messageType() const
    self.assertAnswer(one.messageType(), QtMsgType.QtWarningMsg)
    self.assertAnswer(other.messageType(), QtMsgType.QtWarningMsg)

  def test_to_string(self) -> None:
    """What 'toString' answers."""
    one, other = self.one, self.other
    #  QString QQmlError::toString() const
    self.assertAnswer(one.toString(), '<Unknown File>: ')
    self.assertAnswer(other.toString(), '<Unknown File>: ')

  def test_set_url(self) -> None:
    """What 'setUrl' answers."""
    one, other = self.one, self.other
    #  void QQmlError::setUrl(const QUrl &a0)
    one.setUrl(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(
        one.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.toString(),
        'https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top: ')
    other.setUrl(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.url(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.toString(), 'file:///home/me/notes.txt: ')

  def test_set_description(self) -> None:
    """What 'setDescription' answers."""
    one, other = self.one, self.other
    #  void QQmlError::setDescription(const QString &a0)
    one.setDescription('Hello World')
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.description(), 'Hello World')
    self.assertAnswer(one.toString(), '<Unknown File>: Hello World')
    other.setDescription('abcdefgh')
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.description(), 'abcdefgh')
    self.assertAnswer(other.toString(), '<Unknown File>: abcdefgh')

  def test_set_line(self) -> None:
    """What 'setLine' answers."""
    one, other = self.one, self.other
    #  void QQmlError::setLine(int a0)
    one.setLine(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.line(), 2)
    self.assertAnswer(one.toString(), '<Unknown File>:2: ')
    other.setLine(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.line(), 3)
    self.assertAnswer(other.toString(), '<Unknown File>:3: ')

  def test_set_column(self) -> None:
    """What 'setColumn' answers."""
    one, other = self.one, self.other
    #  void QQmlError::setColumn(int a0)
    one.setColumn(2)
    self.assertAnswer(one.isValid(), True)
    self.assertAnswer(one.column(), 2)
    other.setColumn(3)
    self.assertAnswer(other.isValid(), True)
    self.assertAnswer(other.column(), 3)

  def test_set_object(self) -> None:
    """What 'setObject' answers."""
    one, other = self.one, self.other
    #  void QQmlError::setObject(QObject *a0)
    a0 = QObject()
    one.setObject(a0)
    self.assertAnswer(one.isValid(), True)
    a02 = QObject()
    other.setObject(a02)
    self.assertAnswer(other.isValid(), True)

  def test_eq(self) -> None:
    """What 'operator==' answers."""
    one, other = self.one, self.other
    #  bool operator==(const QQmlError &a, const QQmlError &b)
    self.assertAnswer(one == other, True)
    self.assertAnswer(other == one, True)
    self.assertAnswer(one == one, True)
    self.assertAnswer(other == QQmlError(), True)

  def test_made(self) -> None:
    """What a new QQmlError answers."""
    one, other = self.one, self.other
    #  QQmlError::QQmlError()
    made = QQmlError()
    #  QQmlError::QQmlError(const QQmlError &a0)
    made = QQmlError(other)
    made = QQmlError(one)

  def test_swap(self) -> None:
    """What 'swap' answers."""
    one, other = self.one, self.other
    #  void QQmlError::swap(QQmlError &other)
    one.swap(other)
    other.swap(one)
