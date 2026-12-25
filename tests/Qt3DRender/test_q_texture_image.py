"""
TestQTextureImage asks each function of QTextureImage what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DCore import QNode
from cutienator.Qt3DRender import QTextureImage
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQTextureImage(CharonTest):
  """The functions of QTextureImage."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QTextureImage()
    self.other = QTextureImage()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DRender::QTextureImage::tr(const char *s, const char *c,
    #      int n)
    self.assertAnswer(
        QTextureImage.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QTextureImage.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QTextureImage.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QTextureImage.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DRender::QTextureImage::metaObject() const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DRender::QTextureImage::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DRender::QTextureImage::status() const
    self.assertAnswer(one.status(), QTextureImage.Status.NULL)
    self.assertAnswer(other.status(), QTextureImage.Status.NULL)

  def test_is_mirrored(self) -> None:
    """What 'isMirrored' answers."""
    one, other = self.one, self.other
    #  bool Qt3DRender::QTextureImage::isMirrored() const
    self.assertAnswer(one.isMirrored(), True)
    self.assertAnswer(other.isMirrored(), True)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImage::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_set_mirrored(self) -> None:
    """What 'setMirrored' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImage::setMirrored(bool mirrored)
    one.setMirrored(True)
    other.setMirrored(False)
    self.assertAnswer(other.isMirrored(), False)

  def test_set_status(self) -> None:
    """What 'setStatus' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImage::setStatus(Status status)
    one.setStatus(QTextureImage.Status.Loading)
    self.assertAnswer(one.status(), QTextureImage.Status.Loading)
    other.setStatus(QTextureImage.Status.Error)
    self.assertAnswer(other.status(), QTextureImage.Status.Error)

  def test_made(self) -> None:
    """What a new QTextureImage answers."""
    #  Qt3DRender::QTextureImage::QTextureImage(Qt3DCore::QNode *parent)
    parent = QNode()
    made = QTextureImage(parent)
    parent2 = QNode()
    made = QTextureImage(parent2)
    made = QTextureImage()

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImage::sourceChanged(const QUrl &source)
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
    #  void Qt3DRender::QTextureImage::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QTextureImage.Status.Loading,),
        (QTextureImage.Status.Loading,))
    self.assertEmits(
        other.statusChanged,
        (QTextureImage.Status.Error,),
        (QTextureImage.Status.Error,))

  def test_mirrored_changed(self) -> None:
    """What 'mirroredChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DRender::QTextureImage::mirroredChanged(bool mirrored)
    self.assertEmits(one.mirroredChanged, (True,), (True,))
    self.assertEmits(other.mirroredChanged, (False,), (False,))
