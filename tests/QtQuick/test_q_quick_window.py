"""
TestQQuickWindow asks each function of QQuickWindow what Qt answers in C++.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.Charon: the answers are those of Qt 6.12.0, asked
#  in C++. Changes made here are lost.
from __future__ import annotations

from cutienator.QtGui import QColor, QGuiApplication, QWindow
from cutienator.QtQuick import QQuickGraphicsConfiguration
from cutienator.QtQuick import QQuickGraphicsDevice, QQuickRenderTarget
from cutienator.QtQuick import QQuickWindow

from tests.charon_test import CharonTest


class TestQQuickWindow(CharonTest):
  """The functions of QQuickWindow."""

  __needed_application__ = QGuiApplication

  def setUp(self) -> None:
    """The objects the calls are made on."""
    self.one = QQuickWindow()
    self.other = QQuickWindow()

  def test_render_target(self) -> None:
    """What 'renderTarget' answers."""
    one, other = self.one, self.other
    #  QQuickRenderTarget QQuickWindow::renderTarget() const
    given = one.renderTarget()
    self.assertIs(type(given), QQuickRenderTarget)
    given = other.renderTarget()
    self.assertIs(type(given), QQuickRenderTarget)

  def test_color(self) -> None:
    """What 'color' answers."""
    one, other = self.one, self.other
    #  QColor QQuickWindow::color() const
    self.assertAnswer(one.color(), QColor(255, 255, 255, 255))
    self.assertAnswer(other.color(), QColor(255, 255, 255, 255))

  def test_is_persistent_graphics(self) -> None:
    """What 'isPersistentGraphics' answers."""
    one, other = self.one, self.other
    #  bool QQuickWindow::isPersistentGraphics() const
    self.assertAnswer(one.isPersistentGraphics(), True)
    self.assertAnswer(other.isPersistentGraphics(), True)

  def test_is_persistent_scene_graph(self) -> None:
    """What 'isPersistentSceneGraph' answers."""
    one, other = self.one, self.other
    #  bool QQuickWindow::isPersistentSceneGraph() const
    self.assertAnswer(one.isPersistentSceneGraph(), True)
    self.assertAnswer(other.isPersistentSceneGraph(), True)

  def test_graphics_device(self) -> None:
    """What 'graphicsDevice' answers."""
    one, other = self.one, self.other
    #  QQuickGraphicsDevice QQuickWindow::graphicsDevice() const
    given = one.graphicsDevice()
    self.assertIs(type(given), QQuickGraphicsDevice)
    given = other.graphicsDevice()
    self.assertIs(type(given), QQuickGraphicsDevice)

  def test_graphics_configuration(self) -> None:
    """What 'graphicsConfiguration' answers."""
    one, other = self.one, self.other
    #  QQuickGraphicsConfiguration QQuickWindow::graphicsConfiguration()
    #      const
    given = one.graphicsConfiguration()
    self.assertIs(type(given), QQuickGraphicsConfiguration)
    given = other.graphicsConfiguration()
    self.assertIs(type(given), QQuickGraphicsConfiguration)

  def test_set_color(self) -> None:
    """What 'setColor' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::setColor(const QColor &color)
    one.setColor(QColor(12, 34, 56))
    self.assertAnswer(one.color(), QColor(12, 34, 56, 255))
    other.setColor(QColor(200, 100, 50, 128))
    self.assertAnswer(other.color(), QColor(200, 100, 50, 128))

  def test_set_persistent_graphics(self) -> None:
    """What 'setPersistentGraphics' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::setPersistentGraphics(bool persistent)
    one.setPersistentGraphics(True)
    other.setPersistentGraphics(False)
    self.assertAnswer(other.isPersistentGraphics(), False)

  def test_set_persistent_scene_graph(self) -> None:
    """What 'setPersistentSceneGraph' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::setPersistentSceneGraph(bool persistent)
    one.setPersistentSceneGraph(True)
    other.setPersistentSceneGraph(False)
    self.assertAnswer(other.isPersistentSceneGraph(), False)

  def test_made(self) -> None:
    """What a new QQuickWindow answers."""
    #  QQuickWindow::QQuickWindow(QWindow *parent)
    parent = QWindow()
    made = QQuickWindow(parent)
    parent2 = QWindow()
    made = QQuickWindow(parent2)
    made = QQuickWindow()

  def test_frame_swapped(self) -> None:
    """What 'frameSwapped' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::frameSwapped()
    self.assertEmits(one.frameSwapped, (), ())
    self.assertEmits(other.frameSwapped, (), ())

  def test_scene_graph_initialized(self) -> None:
    """What 'sceneGraphInitialized' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::sceneGraphInitialized()
    self.assertEmits(one.sceneGraphInitialized, (), ())
    self.assertEmits(other.sceneGraphInitialized, (), ())

  def test_scene_graph_invalidated(self) -> None:
    """What 'sceneGraphInvalidated' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::sceneGraphInvalidated()
    self.assertEmits(one.sceneGraphInvalidated, (), ())
    self.assertEmits(other.sceneGraphInvalidated, (), ())

  def test_before_synchronizing(self) -> None:
    """What 'beforeSynchronizing' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::beforeSynchronizing()
    self.assertEmits(one.beforeSynchronizing, (), ())
    self.assertEmits(other.beforeSynchronizing, (), ())

  def test_after_synchronizing(self) -> None:
    """What 'afterSynchronizing' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::afterSynchronizing()
    self.assertEmits(one.afterSynchronizing, (), ())
    self.assertEmits(other.afterSynchronizing, (), ())

  def test_before_rendering(self) -> None:
    """What 'beforeRendering' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::beforeRendering()
    self.assertEmits(one.beforeRendering, (), ())
    self.assertEmits(other.beforeRendering, (), ())

  def test_after_rendering(self) -> None:
    """What 'afterRendering' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::afterRendering()
    self.assertEmits(one.afterRendering, (), ())
    self.assertEmits(other.afterRendering, (), ())

  def test_after_animating(self) -> None:
    """What 'afterAnimating' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::afterAnimating()
    self.assertEmits(one.afterAnimating, (), ())
    self.assertEmits(other.afterAnimating, (), ())

  def test_scene_graph_about_to_stop(self) -> None:
    """What 'sceneGraphAboutToStop' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::sceneGraphAboutToStop()
    self.assertEmits(one.sceneGraphAboutToStop, (), ())
    self.assertEmits(other.sceneGraphAboutToStop, (), ())

  def test_color_changed(self) -> None:
    """What 'colorChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::colorChanged(const QColor &a0)
    self.assertEmits(
        one.colorChanged, (QColor(12, 34, 56),), (QColor(12, 34, 56, 255),))
    self.assertEmits(
        other.colorChanged,
        (QColor(200, 100, 50, 128),),
        (QColor(200, 100, 50, 128),))

  def test_active_focus_item_changed(self) -> None:
    """What 'activeFocusItemChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::activeFocusItemChanged()
    self.assertEmits(one.activeFocusItemChanged, (), ())
    self.assertEmits(other.activeFocusItemChanged, (), ())

  def test_scene_graph_error(self) -> None:
    """What 'sceneGraphError' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::sceneGraphError(QQuickWindow::SceneGraphError
    #      error, const QString &message)
    self.assertEmits(
        one.sceneGraphError,
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'Hello World'),
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'Hello World'))
    self.assertEmits(
        other.sceneGraphError,
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'abcdefgh'),
        (QQuickWindow.SceneGraphError.ContextNotAvailable, 'abcdefgh'))

  def test_before_render_pass_recording(self) -> None:
    """What 'beforeRenderPassRecording' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::beforeRenderPassRecording()
    self.assertEmits(one.beforeRenderPassRecording, (), ())
    self.assertEmits(other.beforeRenderPassRecording, (), ())

  def test_after_render_pass_recording(self) -> None:
    """What 'afterRenderPassRecording' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::afterRenderPassRecording()
    self.assertEmits(one.afterRenderPassRecording, (), ())
    self.assertEmits(other.afterRenderPassRecording, (), ())

  def test_palette_changed(self) -> None:
    """What 'paletteChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::paletteChanged()
    self.assertEmits(one.paletteChanged, (), ())
    self.assertEmits(other.paletteChanged, (), ())

  def test_palette_created(self) -> None:
    """What 'paletteCreated' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::paletteCreated()
    self.assertEmits(one.paletteCreated, (), ())
    self.assertEmits(other.paletteCreated, (), ())

  def test_before_frame_begin(self) -> None:
    """What 'beforeFrameBegin' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::beforeFrameBegin()
    self.assertEmits(one.beforeFrameBegin, (), ())
    self.assertEmits(other.beforeFrameBegin, (), ())

  def test_after_frame_end(self) -> None:
    """What 'afterFrameEnd' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::afterFrameEnd()
    self.assertEmits(one.afterFrameEnd, (), ())
    self.assertEmits(other.afterFrameEnd, (), ())

  def test_device_pixel_ratio_changed(self) -> None:
    """What 'devicePixelRatioChanged' answers."""
    one, other = self.one, self.other
    #  void QQuickWindow::devicePixelRatioChanged()
    self.assertEmits(one.devicePixelRatioChanged, (), ())
    self.assertEmits(other.devicePixelRatioChanged, (), ())

class TestQQuickWindowOfQt(TestQQuickWindow):
  """The same of objects Qt made itself, which another ritual asks."""

  def setUp(self) -> None:
    """Has them taken for such."""
    super().setUp()
    self.takeForQts(self.one, self.other)
