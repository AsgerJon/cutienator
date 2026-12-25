"""
TestQTextureLoader asks each function of QTextureLoader what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QAbstractTexture, QTextureLoader
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureLoader(CharonTest):
  """The functions of QTextureLoader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureLoader()
    self.other = QTextureLoader()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTextureLoader::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTextureLoader.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextureLoader.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextureLoader.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextureLoader.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTextureLoader::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QTextureLoader::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_is_mirrored(self) -> None:
    """What 'isMirrored' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QTextureLoader::isMirrored() const
    self.assertAnswer(one.isMirrored(), True)
    self.assertAnswer(other.isMirrored(), True)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureLoader::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(one.format(), QAbstractTexture.TextureFormat.NoFormat)
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(
        other.format(), QAbstractTexture.TextureFormat.NoFormat)

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureLoader::setMirrored(bool mirrored)
    one.setMirrored(True)
    other.setMirrored(False)
    self.assertAnswer(other.isMirrored(), False)

  def test_made(self) -> None:
    """What a new QTextureLoader answers."""
    #  Qt3DRender::QTextureLoader::QTextureLoader(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTextureLoader(parent)
    parent2 = QNode()
    made = QTextureLoader(parent2)
    made = QTextureLoader()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureLoader::sourceChanged(const QUrl &source)
    self.assertEmits(
        one.sourceChanged,
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),),
        (QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'),))
    self.assertEmits(
        other.sourceChanged,
        (QUrl('file:///home/me/notes.txt'),),
        (QUrl('file:///home/me/notes.txt'),))

  def test_mirrored_changed(self) -> None:
    """What 'mirroredChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureLoader::mirroredChanged(bool mirrored)
    self.assertEmits(one.mirroredChanged, (True,), (True,))
    self.assertEmits(other.mirroredChanged, (False,), (False,))
