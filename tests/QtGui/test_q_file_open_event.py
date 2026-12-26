"""
TestQFileOpenEvent asks each function of QFileOpenEvent what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QFileOpenEvent, QGuiApplication

from tests.charon_test import CharonTest


class TestQFileOpenEvent(CharonTest):
  """The functions of QFileOpenEvent."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QFileOpenEvent('Hello World')
    self.other = QFileOpenEvent('abcdefgh')

  def test_clone(self) -> None:
    """What 'clone' answers."""
    one, other = self.one, self.other
    #  QFileOpenEvent *QFileOpenEvent::clone() const
    self.assertIsNotNone(one.clone())
    self.assertIsNotNone(other.clone())

  def test_file(self) -> None:
    """What 'file' answers."""
    one, other = self.one, self.other
    #  QString QFileOpenEvent::file() const
    self.assertAnswer(one.file(), 'Hello World')
    self.assertAnswer(other.file(), 'abcdefgh')

  def test_url(self) -> None:
    """What 'url' answers."""
    one, other = self.one, self.other
    #  QUrl QFileOpenEvent::url() const
    self.assertAnswer(one.url(), QUrl('file:Hello%20World'))
    self.assertAnswer(other.url(), QUrl('file:abcdefgh'))

  def test_made(self) -> None:
    """What a new QFileOpenEvent answers."""
    one, other = self.one, self.other
    #  QFileOpenEvent::QFileOpenEvent(const QFileOpenEvent &a0)
    made = QFileOpenEvent(other)
    self.assertAnswer(made.file(), 'abcdefgh')
    self.assertAnswer(made.url(), QUrl('file:abcdefgh'))
    made = QFileOpenEvent(one)
    #  QFileOpenEvent::QFileOpenEvent(const QString &file)
    made = QFileOpenEvent('Hello World')
    made = QFileOpenEvent('abcdefgh')
    self.assertAnswer(made.file(), 'abcdefgh')
    self.assertAnswer(made.url(), QUrl('file:abcdefgh'))
    #  QFileOpenEvent::QFileOpenEvent(const QUrl &url)
    made = QFileOpenEvent(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(made.file(), '')
    self.assertAnswer(
        made.url(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    made = QFileOpenEvent(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(made.file(), '/home/me/notes.txt')
    self.assertAnswer(made.url(), QUrl('file:///home/me/notes.txt'))

class TestQFileOpenEventOfQt(TestQFileOpenEvent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
