"""
TestQt3DQuickWindow asks each function of Qt3DQuickWindow what Qt answers in
C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.Qt3DQuickExtras.Qt3DExtras.Quick import Qt3DQuickWindow
from cutienator.QtCore import QUrl
from cutienator.QtGui import QGuiApplication, QShowEvent, QWindow

from tests.charon_test import CharonTest


class TestQt3DQuickWindow(CharonTest):
  """The functions of Qt3DQuickWindow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = Qt3DQuickWindow()
    self.other = Qt3DQuickWindow()

  def test_tr(self) -> None:
    """What 'tr' answers."""
    #  QString Qt3DExtras::Quick::Qt3DQuickWindow::tr(const char *s, const
    #      char *c, int n)
    self.assertAnswer(
        Qt3DQuickWindow.tr('Hello World', 'abcdefgh', 2), 'Hello World')
    self.assertAnswer(
        Qt3DQuickWindow.tr('abcdefgh', 'x=1; y=2', 3), 'abcdefgh')
    self.assertAnswer(Qt3DQuickWindow.tr('Hello World'), 'Hello World')
    self.assertAnswer(
        Qt3DQuickWindow.tr('Hello World', 'abcdefgh'), 'Hello World')

  def test_meta_object(self) -> None:
    """What 'metaObject' answers."""
    one, other = self.one, self.other
    #  const QMetaObject *Qt3DExtras::Quick::Qt3DQuickWindow::metaObject()
    #      const
    self.assertIsNotNone(one.metaObject())
    self.assertIsNotNone(other.metaObject())

  def test_engine(self) -> None:
    """What 'engine' answers."""
    one, other = self.one, self.other
    #  Qt3DCore::Quick::QQmlAspectEngine
    #      *Qt3DExtras::Quick::Qt3DQuickWindow::engine() const
    self.assertIsNotNone(one.engine())
    self.assertIsNotNone(other.engine())

  def test_camera_aspect_ratio_mode(self) -> None:
    """What 'cameraAspectRatioMode' answers."""
    one, other = self.one, self.other
    #  CameraAspectRatioMode
    #      Qt3DExtras::Quick::Qt3DQuickWindow::cameraAspectRatioMode() const
    self.assertAnswer(
        one.cameraAspectRatioMode(),
        Qt3DQuickWindow.CameraAspectRatioMode.AutomaticAspectRatio)
    self.assertAnswer(
        other.cameraAspectRatioMode(),
        Qt3DQuickWindow.CameraAspectRatioMode.AutomaticAspectRatio)

  def test_set_source(self) -> None:
    """What 'setSource' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Quick::Qt3DQuickWindow::setSource(const QUrl &source)
    one.setSource(QUrl('https://me:pw@example.org:8080/a/b.txt?x=1&y=2#top'))
    other.setSource(QUrl('file:///home/me/notes.txt'))

  def test_set_camera_aspect_ratio_mode(self) -> None:
    """What 'setCameraAspectRatioMode' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Quick::Qt3DQuickWindow::setCameraAspectRatioMode(
    #      CameraAspectRatioMode mode)
    one.setCameraAspectRatioMode(
        Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio)
    self.assertAnswer(
        one.cameraAspectRatioMode(),
        Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio)
    other.setCameraAspectRatioMode(
        Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio)
    self.assertAnswer(
        other.cameraAspectRatioMode(),
        Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio)

  def test_made(self) -> None:
    """What a new Qt3DQuickWindow answers."""
    #  Qt3DExtras::Quick::Qt3DQuickWindow::Qt3DQuickWindow(QWindow *parent)
    parent = QWindow()
    made = Qt3DQuickWindow(parent)
    self.assertAnswer(made.isTopLevel(), False)
    parent2 = QWindow()
    made = Qt3DQuickWindow(parent2)
    self.assertAnswer(made.isTopLevel(), False)
    made = Qt3DQuickWindow()

  def test_register_aspect(self) -> None:
    """What 'registerAspect' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Quick::Qt3DQuickWindow::registerAspect(const QString
    #      &name)
    one.registerAspect('Hello World')
    other.registerAspect('abcdefgh')

  def test_camera_aspect_ratio_mode_changed(self) -> None:
    """What 'cameraAspectRatioModeChanged' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Quick::Qt3DQuickWindow::cameraAspectRatioModeChanged(
    #      CameraAspectRatioMode mode)
    self.assertEmits(
        one.cameraAspectRatioModeChanged,
        (Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio,),
        (Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio,))
    self.assertEmits(
        other.cameraAspectRatioModeChanged,
        (Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio,),
        (Qt3DQuickWindow.CameraAspectRatioMode.UserAspectRatio,))

  def test_show_event(self) -> None:
    """What 'showEvent' answers."""
    one, other = self.one, self.other
    #  void Qt3DExtras::Quick::Qt3DQuickWindow::showEvent(QShowEvent *e)
    e = QShowEvent()
    one.showEvent(e)
    self.assertEqual(len(one.children()), 1)
    e = QShowEvent()
    other.showEvent(e)
    self.assertEqual(len(other.children()), 1)

class TestQt3DQuickWindowOfQt(TestQt3DQuickWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
