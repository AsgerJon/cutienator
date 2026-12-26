"""
TestWindowAndItsCard asks a window of QtQuick what it draws with, and tells
it: the graphics card, what is asked of it, and what is drawn into. By hand:
Charon leaves the graphics card to it. The backend is the one of Qt that
draws nothing.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List

from cutienator.QtCore import QDebug, QPoint, QSize, QThread, QUrl
from cutienator.QtGui import QAccessible, QAccessibleInterface, QRhi
from cutienator.QtGui import QWindow
from cutienator.QtQuick import QQuickGraphicsConfiguration
from cutienator.QtQuick import QQuickGraphicsDevice, QQuickRenderControl
from cutienator.QtQuick import QQuickRenderTarget, QQuickView, QQuickWindow
from cutienator.QtQuick import QSGRendererInterface

from tests.quick_scene import QuickScene

SWITCHES = (
    ('depthBufferFor2D', 'isDepthBufferEnabledFor2D'),
    ('debugLayer', 'isDebugLayerEnabled'),
    ('debugMarkers', 'isDebugMarkersEnabled'),
    ('timestamps', 'timestampsEnabled'),
    ('preferSoftwareDevice', 'prefersSoftwareDevice'),
    ('automaticPipelineCache', 'isAutomaticPipelineCacheEnabled'))


class TestWindowAndItsCard(QuickScene):
  """QQuickWindow, and the classes that say what it draws with."""

  def test_wishes(self) -> None:
    """Each wish is kept by itself, and copied with the others."""
    names = [ask for _, ask in SWITCHES]
    for name, ask in SWITCHES:
      with self.subTest(name=name):
        one = QQuickGraphicsConfiguration()
        before = [getattr(one, each)() for each in names]
        self.assertKept(one, name, not getattr(one, ask)(), ask=ask)
        after = [getattr(one, each)() for each in names]
        self.assertEqual([each for each, old, new in zip(
            names, before, after) if old != new], [ask])
        copy = QQuickGraphicsConfiguration(one)
        self.assertEqual([getattr(copy, each)() for each in names], after)
        window = QQuickWindow()
        window.setGraphicsConfiguration(one)
        kept = window.graphicsConfiguration()
        self.assertEqual([getattr(kept, each)() for each in names], after)

  def test_wishes_said(self) -> None:
    """The words Qt has for them."""
    one = QQuickGraphicsConfiguration()
    one.setDebugLayer(True)
    one.setPipelineCacheSaveFile('needle.bin')
    self.assertIn('isDebugLayerEnabled=true', self.said(one))
    self.assertIn('pipelineCacheSaveFile="needle.bin"', self.said(one))
    one.setDebugLayer(False)
    self.assertIn('isDebugLayerEnabled=false', self.said(one))
    self.assertTrue(
        self.said(one).startswith('QQuickGraphicsConfiguration('))
    for name in QQuickGraphicsConfiguration.preferredInstanceExtensions():
      self.assertTrue(bytes(name).startswith(b'VK_'), name)

  @staticmethod
  def said(one: Any) -> str:
    """Gives what QDebug writes of something."""
    from cutienator.QtCore import QBuffer, QByteArray, QIODevice
    data = QByteArray()
    paper = QBuffer(data)
    paper.open(QIODevice.OpenModeFlag.WriteOnly)
    one.__rlshift__(QDebug(paper))
    paper.close()
    return bytes(data).decode()

  def test_what_draws(self) -> None:
    """The window tells of the backend, and of the frame it is in."""
    window = self.scene()
    self.frame()
    rhi = self.control.rhi()
    info = window.graphicsStateInfo()
    self.assertIsInstance(info, QQuickWindow.GraphicsStateInfo)
    self.assertEqual(info.framesInFlight, rhi.resourceLimit(
        QRhi.ResourceLimit.FramesInFlight))
    self.assertEqual(info.currentFrameSlot, rhi.currentFrameSlot())
    copy = QQuickWindow.GraphicsStateInfo(info)
    self.assertEqual((copy.framesInFlight, copy.currentFrameSlot),
                     (info.framesInFlight, info.currentFrameSlot))
    self.assertIsInstance(
        QQuickWindow.GraphicsStateInfo(), QQuickWindow.GraphicsStateInfo)
    one, names = window.rendererInterface(), QSGRendererInterface
    self.assertEqual(one.graphicsApi(), names.GraphicsApi.Null)
    self.assertEqual(one.shaderType(), names.ShaderType.RhiShader)
    self.assertEqual(one.shaderCompilationType(),
                     names.ShaderCompilationType.OfflineCompilation)
    self.assertEqual(one.shaderSourceType(),
                     names.ShaderSourceType.ShaderSourceFile)
    kinds = names.Resource
    self.assertEqual(one.getResource(window, kinds.RhiResource),
                     rhi.uglySide.getAddress())
    self.assertIsNone(one.getResource(window, kinds.PainterResource))
    self.assertIsNone(one.getResource(None, kinds.RhiResource))
    self.assertIsNone(one.getResource(window, 'none of these'))

  def test_kinds_of_backends(self) -> None:
    """Which of them draw through a QRhi."""
    kinds, ask = (QSGRendererInterface.GraphicsApi,
                  QSGRendererInterface.isApiRhiBased)
    for kind in (kinds.OpenGL, kinds.Vulkan, kinds.Metal, kinds.Null,
                 kinds.Direct3D11, kinds.Direct3D12):
      self.assertTrue(ask(kind), kind)
    for kind in (kinds.Unknown, kinds.Software, kinds.OpenVG):
      self.assertFalse(ask(kind), kind)

  def test_read_aloud(self) -> None:
    """A window is found by what reads a screen aloud."""
    window = QQuickWindow()
    window.setTitle('hay')
    one = window.accessibleRoot()
    self.assertIsInstance(one, QAccessibleInterface)
    self.assertIs(one.object(), window)
    self.assertEqual(one.role(), QAccessible.Role.Window)
    self.assertEqual(one.text(QAccessible.Text.Name), 'hay')

  def test_real_window(self) -> None:
    """A control may say in which window its own is seen, and where."""
    asked, real = [], QWindow()

    class Own(QQuickRenderControl):
      """One that is seen in another window."""

      def renderWindow(self, place: Any) -> Any:
        """Notes what Qt's own says, and says better."""
        asked.append(super().renderWindow(place))
        if place is not None:
          place.setX(12)
          place.setY(34)
        return real

    control = Own()
    window, place = QQuickWindow(control), QPoint(1, 2)
    #  The new window has asked already.
    del asked[:]
    self.assertIs(
        QQuickRenderControl.renderWindowFor(window, place), real)
    self.assertEqual(place, QPoint(12, 34))
    self.assertIs(QQuickRenderControl.renderWindowFor(window), real)
    self.assertEqual(asked, [None, None])
    self.assertIsNone(QQuickRenderControl.renderWindowFor(QQuickWindow()))
    self.assertIsNone(QQuickRenderControl.renderWindowFor(None))
    plain = QQuickRenderControl()
    other = QQuickWindow(plain)
    self.assertIsNone(QQuickRenderControl.renderWindowFor(other))

  def test_targets(self) -> None:
    """What a scene is drawn into: a texture or a buffer of OpenGL."""
    rgba, size = 0x8058, QSize(64, 48)
    make = QQuickRenderTarget.fromOpenGLTexture
    plain = QQuickRenderTarget.Flags()
    whole = [
        make(5, size), make(5, size, 4), make(6, size), make(5, QSize(8, 8)),
        make(5, rgba, size, 2), make(5, rgba, size, 1, 3, plain),
        QQuickRenderTarget.fromOpenGLRenderBuffer(5, size),
        QQuickRenderTarget.fromOpenGLRenderBuffer(5, size, 4)]
    for number, one in enumerate(whole):
      self.assertFalse(one.isNull())
      self.assertEqual([one == other for other in whole],
                       [number == at for at in range(len(whole))], number)
    self.assertEqual(make(5, size), make(5, size, 1))
    #  Format 0 is the one that is taken where none is said.
    self.assertEqual(make(5, 0, size), make(5, size))
    self.assertEqual(make(5, rgba, size, 2),
                     make(5, rgba, size, 2, 1, plain))
    for one in (make(0, size), make(5, QSize()), make(0, rgba, size),
                make(0, rgba, size, 1, 2, plain),
                QQuickRenderTarget.fromOpenGLRenderBuffer(0, size),
                QQuickRenderTarget.fromOpenGLRenderBuffer(5, QSize(0, 9))):
      self.assertTrue(one.isNull())

  def test_cards(self) -> None:
    """A card may be named by what a program has of it already."""
    self.assertTrue(QQuickGraphicsDevice().isNull())
    made = [QQuickGraphicsDevice.fromPhysicalDevice(None),
            QQuickGraphicsDevice.fromDeviceObjects(None, None, 1),
            QQuickGraphicsDevice.fromDeviceObjects(None, None, 1, 2),
            QQuickGraphicsDevice.fromOpenGLContext(None)]
    for number, one in enumerate(made):
      with self.subTest(number=number):
        self.assertFalse(one.isNull())
        self.assertFalse(QQuickGraphicsDevice(one).isNull())
    window = QQuickWindow()
    self.assertTrue(window.graphicsDevice().isNull())
    window.setGraphicsDevice(made[0])
    self.assertFalse(window.graphicsDevice().isNull())

  def test_thread(self) -> None:
    """What draws may do so beside the program, in a thread told of."""
    control, seen = QQuickRenderControl(), []
    window = QQuickWindow(control)

    class Painter(QThread):
      """Draws two frames."""

      def run(self) -> None:
        """Everything of the card is done here."""
        seen.append(control.initialize())
        for _ in range(2):
          control.beginFrame()
          seen.append(control.sync())
          control.render()
          control.endFrame()
        seen.append(control.rhi().thread() == QThread.currentThread())
        control.invalidate()

    painter = Painter()
    control.prepareThread(painter)
    control.polishItems()
    painter.start()
    self.assertTrue(painter.wait(30000))
    self.assertEqual(len(seen), 4)
    self.assertTrue(seen[0] and seen[3])
    self.assertFalse(window.isSceneGraphInitialized())

  def test_view(self) -> None:
    """A view shows a type of a module, as large as that or as itself."""
    timed = []  # type: List[int]

    class Own(QQuickView):
      """Notes that it was time."""

      def timerEvent(self, event: Any) -> None:
        """Hands it on."""
        timed.append(event.timerId())
        super().timerEvent(event)

    one = Own()
    one.setResizeMode(QQuickView.ResizeMode.SizeViewToRootObject)
    one.loadFromModule('QtQuick', 'Rectangle')
    self.assertEqual(one.status(), QQuickView.Status.Ready,
                     [each.toString() for each in one.errors()])
    root = one.rootObject()
    self.assertEqual(root.metaObject().className(), 'QQuickRectangle')
    one.show()
    root.setWidth(70.)
    root.setHeight(50.)
    self.until(lambda: one.width() == 70)
    self.assertTrue(timed)
    self.assertEqual(one.sizeHint(), QSize(70, 50))
    one.close()
    one.loadFromModule('QtQuick', 'NoneOfThese')
    self.assertEqual(one.status(), QQuickView.Status.Error)

  def test_view_with_a_control(self) -> None:
    """A view may be drawn when the program says so."""
    control = QQuickRenderControl()
    one = QQuickView(QUrl('file:///none/of/these.qml'), control)
    self.assertIs(control.window(), one)
    self.assertEqual(one.source(), QUrl('file:///none/of/these.qml'))
    self.until(lambda: one.status() == QQuickView.Status.Error)
