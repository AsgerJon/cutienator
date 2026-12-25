"""
TestQSceneLoader asks each function of QSceneLoader what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QSceneLoader
from cutienator.QtCore import QStringList, QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQSceneLoader(CharonTest):
  """The functions of QSceneLoader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QSceneLoader()
    self.other = QSceneLoader()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QSceneLoader::tr(const char *s, const char *c, int
    #      n)
    self.assertAnswer(
        QSceneLoader.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QSceneLoader.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QSceneLoader.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QSceneLoader.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QSceneLoader::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QSceneLoader::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DRender::QSceneLoader::status() const
    self.assertAnswer(one.status(), QSceneLoader.Status.NULL)
    self.assertAnswer(other.status(), QSceneLoader.Status.NULL)

  def test_entity(self) -> None:
    """What 'entity' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QEntity *Qt3DRender::QSceneLoader::entity(const QString
    #      &entityName) const
    self.assertIsNone(one.entity('Hello World'))
    self.assertIsNone(other.entity('abcdefgh'))

  def test_entity_names(self) -> None:
    """What 'entityNames' answers."""
    one, other = self.one, self.other
    #  QStringList Qt3DRender::QSceneLoader::entityNames() const
    self.assertAnswer(one.entityNames(), QStringList([]))
    self.assertAnswer(other.entityNames(), QStringList([]))

  def test_component(self) -> None:
    """What 'component' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::QComponent *Qt3DRender::QSceneLoader::component(const
    #      QString &entityName, ComponentType componentType) const
    self.assertIsNone(
        one.component(
            'Hello World',
            QSceneLoader.ComponentType.GeometryRendererComponent))
    self.assertIsNone(
        other.component(
            'abcdefgh', QSceneLoader.ComponentType.CameraLensComponent))

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSceneLoader::setSource(const QUrl &arg)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QSceneLoader answers."""
    #  Qt3DRender::QSceneLoader::QSceneLoader(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QSceneLoader(parent)
    parent2 = QNode()
    made = QSceneLoader(parent2)
    made = QSceneLoader()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSceneLoader::sourceChanged(const QUrl &source)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QSceneLoader::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QSceneLoader.Status.Loading,),
        (QSceneLoader.Status.Loading,))
    self.assertEmits(
        other.statusChanged,
        (QSceneLoader.Status.Error,),
        (QSceneLoader.Status.Error,))
