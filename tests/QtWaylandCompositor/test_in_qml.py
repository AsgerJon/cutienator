"""
TestInQml has QML write a whole compositor, as Qt's docs show it, and asks
from Python what QML has made: there Python calls the functions Qt's own
objects have. By hand: Charon makes no object by QML.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QByteArray, QPointF, QUrl
from cutienator.QtGui import QColor

from tests.wayland_server import WaylandServer

for part in ('QtWaylandCompositorQtShell', 'QtWaylandCompositor',
             'QtQuick', 'QtQml'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtQml import QQmlComponent, QQmlEngine  # noqa: E402
from cutienator import QtWaylandCompositor as wayland  # noqa: E402
from cutienator import QtWaylandCompositorQtShell as shells  # noqa: E402

IN_QML = b'''
import QtQuick
import QtQuick.Window
import QtWayland.Compositor
import QtWayland.Compositor.XdgShell
import QtWayland.Compositor.QtShell
WaylandCompositor {
  id: whole
  socketName: "charon-qml"
  property var tops: []
  property Item shown: item
  property QtObject windows: windows
  WaylandOutput {
    sizeFollowsWindow: true
    window: Window {
      width: 640; height: 480; visible: true
      WaylandQuickItem { id: item; x: 50; y: 60 }
    }
  }
  XdgShell {
    onToplevelCreated: (top, surface) => {
      item.surface = surface.surface
      whole.tops = [top]
    }
  }
  QtShell { id: windows }
}
'''


class TestInQml(WaylandServer):
  """QWaylandQuickCompositor and what lies in it, as QML makes them."""

  __needed_parts__ = ('QtWaylandCompositor', 'QtWaylandCompositorQtShell',
                      'QtQuick', 'QtQml')

  def setUp(self) -> None:
    """Has QML make the compositor."""
    super().setUp()
    self.maker = QQmlEngine()
    self.part = QQmlComponent(self.maker)
    self.part.setData(QByteArray(IN_QML), QUrl('file:///needle.qml'))
    if 'is not installed' in self.part.errorString():
      raise SkipTest('the QML of the compositor is not here')
    self.assertEqual(self.part.errorString(), '')
    self.server = self.part.create()
    self.addCleanup(self.server.deleteLater)

  def show_(self) -> Any:
    """Has the program show its window, and gives its surface."""
    self.item = self.server.property('shown').value()
    self.output, = self.server.outputs()
    self.showOn(self.output)
    self.startProgram(self.server, 'xdg-shell')
    self.untilShown(lambda: self.item.surface() is not None
                    and self.item.surface().hasContent())
    return self.item.surface()

  def test_made(self) -> None:
    """QML has made the compositor, its screen and its shell."""
    one = self.server
    self.assertIsInstance(one, wayland.QWaylandQuickCompositor)
    self.assertTrue(one.isCreated())
    self.assertEqual(bytes(one.socketName()), b'charon-qml')
    output, = one.outputs()
    self.assertIsInstance(output, wayland.QWaylandQuickOutput)
    self.assertIs(one.defaultOutput(), output)
    self.until(lambda: shells.QWaylandQtShell.findIn(one))
    found = shells.QWaylandQtShell.findIn(one)
    self.assertTrue(found.isInitialized())
    self.assertIs(found, one.property('windows').value())
    self.assertEqual(
        wayland.QWaylandCompositorExtension.extensionInterface(found),
        shells.QWaylandQtShell.interface())
    #  What QML has said to it once does nothing a second time.
    before = [*one.extensions()]
    found.classBegin()
    found.componentComplete()
    self.assertTrue(found.isInitialized())
    self.assertEqual([*one.extensions()], before)

  def test_begun_by_hand(self) -> None:
    """A shell that QML has made and not yet told that it is done begins as
    the program tells it."""
    server, part = wayland.QWaylandCompositor(), QQmlComponent(self.maker)
    server.setSocketName(b'charon-later')
    server.create()
    part.setData(
        QByteArray(b'import QtWayland.Compositor.QtShell\nQtShell { }'),
        QUrl('file:///later.qml'))
    one = part.beginCreate(self.maker.rootContext())
    self.assertEqual(part.errorString(), '')
    self.addCleanup(one.deleteLater)
    one.setExtensionContainer(server)
    one.classBegin()
    self.assertFalse(one.isInitialized())
    self.assertIsNone(shells.QWaylandQtShell.findIn(server))
    one.componentComplete()
    self.assertTrue(one.isInitialized())
    self.assertIs(shells.QWaylandQtShell.findIn(server), one)
    part.completeCreate()

  def test_more_devices(self) -> None:
    """The compositor makes a seat and devices for whoever asks."""
    one = self.server
    seat = one.createSeat()
    self.assertIs(type(seat), wayland.QWaylandSeat)
    self.assertIsNot(seat, one.defaultSeat())
    self.assertIs(seat.compositor(), one)
    #  Kept: each belongs to the program that asked.
    self.held = [seat]
    for name in ('Pointer', 'Keyboard', 'Touch'):
      with self.subTest(name=name):
        made = getattr(one, 'create%sDevice' % name)(one.defaultSeat())
        self.held.append(made)
        self.assertIs(type(made), getattr(wayland, 'QWayland' + name))
        self.assertIs(made.seat(), one.defaultSeat())
        self.assertIsNot(
            made, getattr(one.defaultSeat(), name.lower())())

  def test_shown(self) -> None:
    """The item of QML shows the window, takes the keys for it, and its
    picture is grabbed."""
    surface = self.show_()
    seat = self.server.defaultSeat()
    self.item.takeFocus()
    self.assertIs(seat.keyboardFocus(), surface)
    seat.setKeyboardFocus(None)
    self.item.takeFocus(seat)
    self.assertIs(seat.keyboardFocus(), surface)
    window = self.item.window()
    self.until(lambda: window.grabWindow().pixelColor(110, 100) == QColor(
        200, 40, 10))
    view, given = wayland.QWaylandView(), []  # type: Any, List[Any]
    view.setSurface(surface)
    view.setOutput(self.output)
    self.tell('color #1428c8')
    self.until(lambda: view.advance() and view.currentBuffer().image(
        ).pixelColor(60, 40) == QColor(20, 40, 200))
    grabber = wayland.QWaylandSurfaceGrabber(surface)
    grabber.success.connect(
        lambda image: given.append(image.pixelColor(60, 40)))
    self.server.grabSurface(grabber, view.currentBuffer())
    wayland.QWaylandCompositor.grabSurface(
        self.server, grabber, view.currentBuffer())
    self.assertEqual(given, [QColor(20, 40, 200)] * 2)
    #  A picture in shared memory has nothing of the graphics card.
    held = view.currentBuffer()
    self.assertTrue(held.isSharedMemory())
    self.assertEqual(held.lockNativeBuffer(), 0)
    held.unlockNativeBuffer(0)
    self.assertEqual(
        held.image().pixelColor(60, 40), QColor(20, 40, 200))
    #  Whoever draws anew asks the screen to be drawn: so does 'update'.
    drawn = []  # type: List[int]
    window.afterRendering.connect(lambda: drawn.append(1))
    for update in (self.output.update, lambda: (
        wayland.QWaylandOutput.update(self.output))):
      self.until(lambda: not self.busy(window, drawn))
      update()
      self.until(lambda: drawn)
    seat.sendMouseMoveEvent(view, QPointF(3., 4.), QPointF(3., 4.))
    self.assertEqual(self.wait('move')[1:3], [3., 4.])

  def busy(self, window: Any, drawn: List[int]) -> bool:
    """Says whether a window was drawn within a moment in which nobody
    asked for it."""
    del drawn[:]
    for _ in range(20):
      self.app.processEvents()
    return bool(drawn)

  def test_begun_by_the_program(self) -> None:
    """What QML tells a shell as it is made, the program may tell one of
    its own class."""
    notes = []  # type: List[str]

    class Own(shells.QWaylandQtShellQuickExtension):
      """Notes both, and hands them on."""

      def classBegin(self) -> None:
        """QML begins."""
        notes.append('classBegin')
        super().classBegin()

      def componentComplete(self) -> None:
        """QML is done."""
        notes.append('componentComplete')
        super().componentComplete()

    server = wayland.QWaylandCompositor()
    server.setSocketName(b'charon-begun')
    server.create()
    one = Own()
    one.setExtensionContainer(server)
    one.classBegin()
    self.assertFalse(one.isInitialized())
    one.componentComplete()
    self.assertEqual(notes, ['classBegin', 'componentComplete'])
    self.until(one.isInitialized)
    self.assertIs(shells.QWaylandQtShell.findIn(server), one)
