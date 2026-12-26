"""
TestQQmlComponent asks each function of QQmlComponent what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QCoreApplication, QObject, QUrl
from cutienator.QtQml import QQmlComponent, QQmlEngine

from tests.charon_test import CharonTest


class TestQQmlComponent(CharonTest):
  """The functions of QQmlComponent."""

  __needed_application__ = QCoreApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlComponent()
    self.other = QQmlComponent()

  def test_made(self) -> None:
    """What a new QQmlComponent answers."""
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, QObject *parent)
    a011 = QQmlEngine()
    parent = QObject()
    made = QQmlComponent(a011, parent)
    a012 = QQmlEngine()
    parent2 = QObject()
    made = QQmlComponent(a012, parent2)
    a013 = QQmlEngine()
    made = QQmlComponent(a013)
    #  QQmlComponent::QQmlComponent(QObject *parent)
    parent3 = QObject()
    made = QQmlComponent(parent3)
    parent4 = QObject()
    made = QQmlComponent(parent4)
    made = QQmlComponent()
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString &fileName,
    #      QObject *parent)
    a014 = QQmlEngine()
    parent5 = QObject()
    made = QQmlComponent(a014, 'Hello World', parent5)
    a015 = QQmlEngine()
    parent6 = QObject()
    made = QQmlComponent(a015, 'abcdefgh', parent6)
    a016 = QQmlEngine()
    made = QQmlComponent(a016, 'Hello World')
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QString &fileName,
    #      CompilationMode mode, QObject *parent)
    a017 = QQmlEngine()
    parent7 = QObject()
    made = QQmlComponent(
        a017,
        'Hello World',
        QQmlComponent.CompilationMode.Asynchronous,
        parent7)
    a018 = QQmlEngine()
    parent8 = QObject()
    made = QQmlComponent(
        a018,
        'abcdefgh',
        QQmlComponent.CompilationMode.Asynchronous,
        parent8)
    a019 = QQmlEngine()
    made = QQmlComponent(
        a019, 'Hello World', QQmlComponent.CompilationMode.Asynchronous)
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url, QObject
    #      *parent)
    a020 = QQmlEngine()
    parent9 = QObject()
    made = QQmlComponent(
        a020,
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        parent9)
    a021 = QQmlEngine()
    parent10 = QObject()
    made = QQmlComponent(a021, QUrl('file:///home/me/notes.txt'), parent10)
    a022 = QQmlEngine()
    made = QQmlComponent(
        a022, QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QQmlComponent::QQmlComponent(QQmlEngine *a0, const QUrl &url,
    #      CompilationMode mode, QObject *parent)
    a023 = QQmlEngine()
    parent11 = QObject()
    made = QQmlComponent(
        a023,
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QQmlComponent.CompilationMode.Asynchronous,
        parent11)
    a024 = QQmlEngine()
    parent12 = QObject()
    made = QQmlComponent(
        a024,
        QUrl('file:///home/me/notes.txt'),
        QQmlComponent.CompilationMode.Asynchronous,
        parent12)
    a025 = QQmlEngine()
    made = QQmlComponent(
        a025,
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),
        QQmlComponent.CompilationMode.Asynchronous)
    #  QQmlComponent::QQmlComponent(QQmlEngine *engine, QAnyStringView uri,
    #      QAnyStringView typeName, QObject *parent)
    engine5 = QQmlEngine()
    parent13 = QObject()
    made = QQmlComponent(engine5, 'Hello World', 'abcdefgh', parent13)
    engine6 = QQmlEngine()
    parent14 = QObject()
    made = QQmlComponent(engine6, 'abcdefgh', 'x=1; y=2', parent14)
    engine7 = QQmlEngine()
    made = QQmlComponent(engine7, 'Hello World', 'abcdefgh')
    #  QQmlComponent::QQmlComponent(QQmlEngine *engine, QAnyStringView uri,
    #      QAnyStringView typeName, CompilationMode mode, QObject *parent)
    engine8 = QQmlEngine()
    parent15 = QObject()
    made = QQmlComponent(
        engine8,
        'Hello World',
        'abcdefgh',
        QQmlComponent.CompilationMode.Asynchronous,
        parent15)
    engine9 = QQmlEngine()
    parent16 = QObject()
    made = QQmlComponent(
        engine9,
        'abcdefgh',
        'x=1; y=2',
        QQmlComponent.CompilationMode.Asynchronous,
        parent16)
    engine10 = QQmlEngine()
    made = QQmlComponent(
        engine10,
        'Hello World',
        'abcdefgh',
        QQmlComponent.CompilationMode.Asynchronous)

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlComponent::statusChanged(QQmlComponent::Status a0)
    self.assertEmits(
        one.statusChanged,
        (QQmlComponent.Status.Ready,),
        (QQmlComponent.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QQmlComponent.Status.Error,),
        (QQmlComponent.Status.Error,))

  def test_progress_changed(self) -> None:
    """What 'progressChanged' answers."""
    one, other = self.one, self.other
    #  void QQmlComponent::progressChanged(qreal a0)
    self.assertEmits(one.progressChanged, (1.5,), (1.5,))
    self.assertEmits(other.progressChanged, (0.25,), (0.25,))

class TestQQmlComponentOfQt(TestQQmlComponent):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
