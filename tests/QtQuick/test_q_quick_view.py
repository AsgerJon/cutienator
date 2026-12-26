"""
TestQQuickView asks each function of QQuickView what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication, QWindow
from cutienator.QtQml import QQmlEngine
from cutienator.QtQuick import QQuickView

from tests.charon_test import CharonTest


class TestQQuickView(CharonTest):
  """The functions of QQuickView."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickView()
    self.other = QQuickView()

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QQuickView::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_resize_mode(self) -> None:
    """What 'resizeMode' answers."""
    one, other = self.one, self.other
    #  ResizeMode QQuickView::resizeMode() const
    self.assertAnswer(
        one.resizeMode(), QQuickView.ResizeMode.SizeViewToRootObject)
    self.assertAnswer(
        other.resizeMode(), QQuickView.ResizeMode.SizeViewToRootObject)

  def test_set_resize_mode(self) -> None:
    """What 'setResizeMode' answers."""
    one, other = self.one, self.other
    #  void QQuickView::setResizeMode(ResizeMode a0)
    one.setResizeMode(QQuickView.ResizeMode.SizeRootObjectToView)
    self.assertAnswer(
        one.resizeMode(), QQuickView.ResizeMode.SizeRootObjectToView)
    other.setResizeMode(QQuickView.ResizeMode.SizeRootObjectToView)
    self.assertAnswer(
        other.resizeMode(), QQuickView.ResizeMode.SizeRootObjectToView)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QQuickView::setSource(const QUrl &a0)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QQuickView answers."""
    #  QQuickView::QQuickView(QWindow *parent)
    parent3 = QWindow()
    made = QQuickView(parent3)
    parent4 = QWindow()
    made = QQuickView(parent4)
    made = QQuickView()
    #  QQuickView::QQuickView(QQmlEngine *engine, QWindow *parent)
    engine3 = QQmlEngine()
    parent5 = QWindow()
    made = QQuickView(engine3, parent5)
    engine4 = QQmlEngine()
    parent6 = QWindow()
    made = QQuickView(engine4, parent6)
    #  QQuickView::QQuickView(const QUrl &source, QWindow *parent)
    parent7 = QWindow()
    made = QQuickView(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent7)
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent8 = QWindow()
    made = QQuickView(QUrl('file:///home/me/notes.txt'), parent8)
    self.assertAnswer(made.source(), QUrl('file:///home/me/notes.txt'))
    made = QQuickView(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QQuickView::QQuickView(QAnyStringView uri, QAnyStringView typeName,
    #      QWindow *parent)
    parent9 = QWindow()
    made = QQuickView('Hello World', 'abcdefgh', parent9)
    parent10 = QWindow()
    made = QQuickView('abcdefgh', 'x=1; y=2', parent10)
    made = QQuickView('Hello World', 'abcdefgh')

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickView::statusChanged(QQuickView::Status a0)
    self.assertEmits(
        one.statusChanged,
        (QQuickView.Status.Ready,),
        (QQuickView.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QQuickView.Status.Error,),
        (QQuickView.Status.Error,))

class TestQQuickViewOfQt(TestQQuickView):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
