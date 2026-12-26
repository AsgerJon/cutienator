"""
TestQQuickWidget asks each function of QQuickWidget what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtCore import QUrl
from cutienator.QtGui import QSurfaceFormat
from cutienator.QtQml import QQmlEngine
from cutienator.QtQuick import QQuickWindow
from cutienator.QtQuickWidgets import QQuickWidget
from cutienator.QtWidgets import QApplication, QWidget

from tests.charon_test import CharonTest


class TestQQuickWidget(CharonTest):
  """The functions of QQuickWidget."""

  __needed_application__ = QApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickWidget()
    self.other = QQuickWidget()

  def test_source(self) -> None:
    """What 'source' answers."""
    one, other = self.one, self.other
    #  QUrl QQuickWidget::source() const
    self.assertAnswer(one.source(), QUrl())
    self.assertAnswer(other.source(), QUrl())

  def test_resize_mode(self) -> None:
    """What 'resizeMode' answers."""
    one, other = self.one, self.other
    #  ResizeMode QQuickWidget::resizeMode() const
    self.assertAnswer(
        one.resizeMode(), QQuickWidget.ResizeMode.SizeViewToRootObject)
    self.assertAnswer(
        other.resizeMode(), QQuickWidget.ResizeMode.SizeViewToRootObject)

  def test_format(self) -> None:
    """What 'format' answers."""
    one, other = self.one, self.other
    #  QSurfaceFormat QQuickWidget::format() const
    given = one.format()
    self.assertIs(type(given), QSurfaceFormat)
    given = other.format()
    self.assertIs(type(given), QSurfaceFormat)

  def test_set_resize_mode(self) -> None:
    """What 'setResizeMode' answers."""
    one, other = self.one, self.other
    #  void QQuickWidget::setResizeMode(ResizeMode a0)
    one.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    self.assertAnswer(
        one.resizeMode(), QQuickWidget.ResizeMode.SizeRootObjectToView)
    other.setResizeMode(QQuickWidget.ResizeMode.SizeRootObjectToView)
    self.assertAnswer(
        other.resizeMode(), QQuickWidget.ResizeMode.SizeRootObjectToView)

  def test_set_format(self) -> None:
    """What 'setFormat' answers."""
    one, other = self.one, self.other
    #  void QQuickWidget::setFormat(const QSurfaceFormat &format)
    one.setFormat(QSurfaceFormat(QSurfaceFormat.FormatOptions.StereoBuffers))
    other.setFormat(QSurfaceFormat())

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void QQuickWidget::setSource(const QUrl &a0)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        one.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))
    self.assertAnswer(other.source(), QUrl('file:///home/me/notes.txt'))

  def test_made(self) -> None:
    """What a new QQuickWidget answers."""
    #  QQuickWidget::QQuickWidget(QWidget *parent)
    parent3 = QWidget()
    made = QQuickWidget(parent3)
    parent4 = QWidget()
    made = QQuickWidget(parent4)
    made = QQuickWidget()
    #  QQuickWidget::QQuickWidget(QQmlEngine *engine, QWidget *parent)
    engine3 = QQmlEngine()
    parent5 = QWidget()
    made = QQuickWidget(engine3, parent5)
    engine4 = QQmlEngine()
    parent6 = QWidget()
    made = QQuickWidget(engine4, parent6)
    #  QQuickWidget::QQuickWidget(const QUrl &source, QWidget *parent)
    parent7 = QWidget()
    made = QQuickWidget(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'), parent7)
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    parent8 = QWidget()
    made = QQuickWidget(QUrl('file:///home/me/notes.txt'), parent8)
    self.assertAnswer(made.source(), QUrl('file:///home/me/notes.txt'))
    made = QQuickWidget(
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    self.assertAnswer(
        made.source(),
        QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    #  QQuickWidget::QQuickWidget(QAnyStringView uri, QAnyStringView
    #      typeName, QWidget *parent)
    parent9 = QWidget()
    made = QQuickWidget('Hello World', 'abcdefgh', parent9)
    parent10 = QWidget()
    made = QQuickWidget('abcdefgh', 'x=1; y=2', parent10)
    made = QQuickWidget('Hello World', 'abcdefgh')

  def test_status_changed(self) -> None:
    """What 'statusChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWidget::statusChanged(QQuickWidget::Status a0)
    self.assertEmits(
        one.statusChanged,
        (QQuickWidget.Status.Ready,),
        (QQuickWidget.Status.Ready,))
    self.assertEmits(
        other.statusChanged,
        (QQuickWidget.Status.Error,),
        (QQuickWidget.Status.Error,))

  def test_scene_graph_error(self) -> None:
    """What 'sceneGraphError' answers."""
    one, other = self.one, self.other
    #  void QQuickWidget::sceneGraphError(QQuickWindow::SceneGraphError
    #      error, const QString &message)
    self.assertEmits(
        one.sceneGraphError,
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'Hello World'),
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'Hello World'))
    self.assertEmits(
        other.sceneGraphError,
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'abcdefgh'),
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'abcdefgh'))

class TestQQuickWidgetOfQt(TestQQuickWidget):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
