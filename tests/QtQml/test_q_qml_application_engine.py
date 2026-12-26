"""
TestQQmlApplicationEngine asks each function of QQmlApplicationEngine what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QUrl
from cutienator.QtQml import QQmlApplicationEngine

from tests.charon_test import CharonTest


class TestQQmlApplicationEngine(CharonTest):
  """The functions of QQmlApplicationEngine."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlApplicationEngine()
    self.other = QQmlApplicationEngine()

  def test_made(self) -> None:
    """What a new QQmlApplicationEngine answers."""
    #  QQmlApplicationEngine::QQmlApplicationEngine(QObject *parent)
    parent = QObject()
    made = QQmlApplicationEngine(parent)
    parent2 = QObject()
    made = QQmlApplicationEngine(parent2)
    made = QQmlApplicationEngine()
    #  QQmlApplicationEngine::QQmlApplicationEngine(const QUrl &url, QObject
    #      *parent)
    parent3 = QObject()
    made = QQmlApplicationEngine(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent3)
    parent4 = QObject()
    made = QQmlApplicationEngine(QUrl('file:///home/me/notes.txt'), parent4)
    made = QQmlApplicationEngine(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QQmlApplicationEngine::QQmlApplicationEngine(QAnyStringView uri,
    #      QAnyStringView typeName, QObject *parent)
    parent5 = QObject()
    made = QQmlApplicationEngine('Hello World', 'abcdefgh', parent5)
    parent6 = QObject()
    made = QQmlApplicationEngine('abcdefgh', 'x=1; y=2', parent6)
    made = QQmlApplicationEngine('Hello World', 'abcdefgh')
    #  QQmlApplicationEngine::QQmlApplicationEngine(const QString &filePath,
    #      QObject *parent)
    parent7 = QObject()
    made = QQmlApplicationEngine('Hello World', parent7)
    parent8 = QObject()
    made = QQmlApplicationEngine('abcdefgh', parent8)
    made = QQmlApplicationEngine('Hello World')

  def test_object_created(self) -> None:
    """What 'objectCreated' answers."""
    one, other = self.one, self.other
    #  void QQmlApplicationEngine::objectCreated(QObject *object, const QUrl
    #      &url)
    object = QObject()
    self.assertEmits(
        one.objectCreated,
        (object, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')),
        (object, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top')))
    object2 = QObject()
    self.assertEmits(
        other.objectCreated,
        (object2, QUrl('file:///home/me/notes.txt')),
        (object2, QUrl('file:///home/me/notes.txt')))

  def test_object_creation_failed(self) -> None:
    """What 'objectCreationFailed' answers."""
    one, other = self.one, self.other
    #  void QQmlApplicationEngine::objectCreationFailed(const QUrl &url)
    self.assertEmits(
        one.objectCreationFailed,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.objectCreationFailed,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))
