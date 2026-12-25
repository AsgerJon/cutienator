"""
TestQAnimationClipLoader asks each function of QAnimationClipLoader what Qt
answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DAnimation import QAnimationClipLoader
from cutienator.Qt3DCore import QNode
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication

from tests.charon_test import CharonTest


class TestQAnimationClipLoader(CharonTest):
  """The functions of QAnimationClipLoader."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QAnimationClipLoader()
    self.other = QAnimationClipLoader()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DAnimation::QAnimationClipLoader::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        QAnimationClipLoader.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        QAnimationClipLoader.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(QAnimationClipLoader.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        QAnimationClipLoader.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DAnimation::QAnimationClipLoader::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl Qt3DAnimation::QAnimationClipLoader::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_status(self) -> None:
    """What 'status' answers."""
    one, other = self.one, self.other
    #  Status Qt3DAnimation::QAnimationClipLoader::status() const
    self.assertAnswer(one.status(), QAnimationClipLoader.Status.NotReady)
    self.assertAnswer(other.status(), QAnimationClipLoader.Status.NotReady)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClipLoader::setSource(const QUrl
    #      &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QAnimationClipLoader answers."""
    #  Qt3DAnimation::QAnimationClipLoader::QAnimationClipLoader(
    #      Qt3DCore::QNode *parent)
    parent = QNode()
    made = QAnimationClipLoader(parent)
    parent2 = QNode()
    made = QAnimationClipLoader(parent2)
    made = QAnimationClipLoader()
    #  Qt3DAnimation::QAnimationClipLoader::QAnimationClipLoader(const QUrl
    #      &source, Qt3DCore::QNode *parent)
    parent3 = QNode()
    made = QAnimationClipLoader(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent3)
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent4 = QNode()
    made = QAnimationClipLoader(QUrl('file:///home/me/notes.txt'), parent4)
    self.assertAnswer(made.source(), QUrl('file:///home/me/notes.txt'))
    made = QAnimationClipLoader(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))

  def test_source_changed(self) -> None:
    """What 'sourceChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DAnimation::QAnimationClipLoader::sourceChanged(const QUrl
    #      &source)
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
    #  void Qt3DAnimation::QAnimationClipLoader::statusChanged(Status status)
    self.assertEmits(
        one.statusChanged,
        (QAnimationClipLoader.Status.Ready,),
        (QAnimationClipLoader.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QAnimationClipLoader.Status.Error,),
        (QAnimationClipLoader.Status.Error,))
