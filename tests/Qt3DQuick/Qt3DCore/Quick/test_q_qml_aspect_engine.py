"""
TestQQmlAspectEngine asks each function of QQmlAspectEngine what Qt answers
in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QAspectEngine
from cutienator.Qt3DQuick.Qt3DCore.Quick import QQmlAspectEngine
from cutienator.QtCore import QObject, QUrl
from cutienator.QtGui import QGuiApplication
from cutienator.QtQml import QQmlEngine

from tests.charon_test import CharonTest


class TestQQmlAspectEngine(CharonTest):
  """The functions of QQmlAspectEngine."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQmlAspectEngine()
    self.other = QQmlAspectEngine()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DCore::Quick::QQmlAspectEngine::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QQmlAspectEngine.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QQmlAspectEngine.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QQmlAspectEngine.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QQmlAspectEngine.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DCore::Quick::QQmlAspectEngine::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DCore::Quick::QQmlAspectEngine::status() const
    self.assertAnswer(one.status(), QQmlAspectEngine.Status.Null)
    self.assertAnswer(other.status(), QQmlAspectEngine.Status.Null)

  def test_qml_engine(self) -> None:
    """What 'qmlEngine' answers."""
    one, other = self.one, self.other
    #  QQmlEngine *Qt3DCore::Quick::QQmlAspectEngine::qmlEngine() const
    self.assertIs(type(one.qmlEngine()), QQmlEngine)
    self.assertIs(type(other.qmlEngine()), QQmlEngine)

  def test_aspect_engine(self) -> None:
    """What 'aspectEngine' answers."""
    one, other = self.one, self.other
    #  QAspectEngine *Qt3DCore::Quick::QQmlAspectEngine::aspectEngine() const
    self.assertIs(type(one.aspectEngine()), QAspectEngine)
    self.assertIs(type(other.aspectEngine()), QAspectEngine)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::Quick::QQmlAspectEngine::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.status(), QQmlAspectEngine.Status.Loading)
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.status(), QQmlAspectEngine.Status.Error)

  def test_made(self) -> None:
    """What a new QQmlAspectEngine answers."""
    #  Qt3DCore::Quick::QQmlAspectEngine::QQmlAspectEngine(QObject *parent)
    parent = QObject()
    made = QQmlAspectEngine(parent)
    parent2 = QObject()
    made = QQmlAspectEngine(parent2)
    made = QQmlAspectEngine()

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::Quick::QQmlAspectEngine::statusChanged(Status a0)
    self.assertEmits(
        one.statusChanged,
        (QQmlAspectEngine.Status.Ready,),
        (QQmlAspectEngine.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QQmlAspectEngine.Status.Error,),
        (QQmlAspectEngine.Status.Error,))

  def test_scene_created(self) -> None:
    """What 'sceneCreated' answers."""
    one, other = self.one, self.other
    #  void Qt3DCore::Quick::QQmlAspectEngine::sceneCreated(QObject
    #      *rootObject)
    rootObject = QObject()
    self.assertEmits(one.sceneCreated, (rootObject,), (rootObject,))
    rootObject2 = QObject()
    self.assertEmits(other.sceneCreated, (rootObject2,), (rootObject2,))
