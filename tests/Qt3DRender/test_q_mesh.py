"""
TestQMesh asks each function of QMesh what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QMesh
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQMesh(CharonTest):
  """The functions of QMesh."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QMesh()
    self.other = QMesh()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QMesh::tr(const char *s, const char *c, int n)
    self.assertAnswer(QMesh.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(QMesh.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QMesh.tr('Hello World'), 'Hello World')
    self.assertAnswer(QMesh.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QMesh::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QMesh::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_mesh_name(self) -> None:
    """What 'meshName' answers."""
    one, other = self.one, self.other
    #  QString Qt3DRender::QMesh::meshName() const
    self.assertAnswer(one.meshName(), '')
    self.assertAnswer(other.meshName(), '')

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DRender::QMesh::status() const
    self.assertAnswer(one.status(), QMesh.Status.NULL)
    self.assertAnswer(other.status(), QMesh.Status.NULL)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMesh::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_mesh_name(self) -> None:
    """What 'setMeshName' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMesh::setMeshName(const QString &meshName)
    one.setMeshName('Hello World')
    self.assertAnswer(one.meshName(), 'Hello World')
    other.setMeshName('abcdefgh')
    self.assertAnswer(other.meshName(), 'abcdefgh')

  def test_made(self) -> None:
    """What a new QMesh answers."""
    #  Qt3DRender::QMesh::QMesh(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QMesh(parent)
    parent2 = QNode()
    made = QMesh(parent2)
    made = QMesh()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMesh::sourceChanged(const QUrl &source)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_mesh_name_changed(self) -> None:
    """What 'meshNameChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMesh::meshNameChanged(const QString &meshName)
    self.assertEmits(one.meshNameChanged, ('Hello World',), ('Hello World',))
    self.assertEmits(other.meshNameChanged, ('abcdefgh',), ('abcdefgh',))

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QMesh::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged, (QMesh.Status.Loading,), (QMesh.Status.Loading,))
    self.assertEmits(
        other.statusChanged, (QMesh.Status.Error,), (QMesh.Status.Error,))
