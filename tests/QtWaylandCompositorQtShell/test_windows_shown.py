"""
TestWindowsShown has a compositor of Python show the window of a program of
its own by the shell Qt has for that, and puts a frame around it. By hand:
a window of that shell is there only once somebody has connected.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QMargins, QPoint, QRect, QSize, Qt

from tests.wayland_server import WaylandServer

for part in ('QtWaylandCompositorQtShell', 'QtWaylandCompositor', 'QtQuick'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtQuick import QQuickItem, QQuickWindow  # noqa: E402
from cutienator import QtWaylandCompositor as wayland  # noqa: E402
from cutienator import QtWaylandCompositorQtShell as shells  # noqa: E402

SURFACE, CHROME = shells.QWaylandQtShellSurface, shells.QWaylandQtShellChrome
STATE = Qt.WindowState
CORNERS = ('topLeft', 'topRight', 'bottomLeft', 'bottomRight')
SIDES = ('left', 'right', 'top', 'bottom')


class TestWindowsShown(WaylandServer):
  """QWaylandQtShell, QWaylandQtShellSurface and QWaylandQtShellChrome."""

  def setUp(self) -> None:
    """A compositor whose windows are items of QtQuick."""
    super().setUp()
    self.server = one = wayland.QWaylandQuickCompositor()
    one.setSocketName(b'charon-qt')
    self.window = QQuickWindow()
    self.window.resize(640, 480)
    self.output = wayland.QWaylandQuickOutput(one, self.window)
    self.shell = shells.QWaylandQtShell(one)
    self.made, self.asked = [], []  # type: List[Any], List[Any]
    self.shell.qtShellSurfaceCreated.connect(self.made.append)
    self.shell.qtShellSurfaceRequested.connect(
        lambda *args: self.asked.append(args))
    one.create()
    self.showOn(self.output)

  def start(self) -> Any:
    """Has the program show its window, and gives it."""
    self.startProgram(self.server, 'qt-shell')
    self.untilShown(
        lambda: self.made and self.made[0].surface().hasContent())
    self.top = self.made[0]
    return self.top

  def framed(self) -> Any:
    """Gives a frame around the window."""
    top = self.start()
    self.item = wayland.QWaylandQuickShellSurfaceItem(
        self.window.contentItem())
    self.item.setOutput(self.output)
    self.item.setShellSurface(top)
    one = CHROME(self.window.contentItem())
    one.setShellSurfaceItem(self.item)
    return one

  @staticmethod
  def bar(width: float, height: float) -> QQuickItem:
    """Gives a part of a frame."""
    one = QQuickItem()
    one.setWidth(width)
    one.setHeight(height)
    return one

  def settled(self, rect: QRect) -> None:
    """Waits until the program has drawn its window anew, there."""
    self.wait('size', rect.width(), rect.height())
    self.until(lambda: self.top.windowGeometry() == rect)

  def test_window(self) -> None:
    """What the program says of its window, and what it is told."""
    one = self.start()
    surface, resource = self.asked[0]
    self.assertIs(one.surface(), surface)
    self.assertIs(SURFACE.findIn(surface), one)
    self.assertIs(SURFACE.fromResource(resource.resource()), one)
    self.assertIsNone(SURFACE.fromResource(None))
    self.assertEqual(bytes(SURFACE.role().name()), b'qt_shell_surface')
    self.assertEqual(
        bytes(SURFACE.interfaceName()), b'zqt_shell_surface_v1')
    self.assertEqual(one.windowTitle(), 'hay')
    self.assertEqual(one.minimumSize(), QSize(60, 50))
    self.assertEqual(one.maximumSize(), QSize(600, 500))
    self.assertEqual(
        one.windowFlags() & Qt.WindowType.WindowType_Mask.value,
        Qt.WindowType.Window.value)
    self.assertEqual(one.windowState(), STATE.WindowNoState.value)
    told, moved = [], []
    one.windowGeometryChanged.connect(
        lambda: told.append(one.windowGeometry()))
    one.positionAutomaticChanged.connect(
        lambda: moved.append(one.positionAutomatic()))
    self.assertTrue(one.positionAutomatic())
    one.setWindowPosition(QPoint(50, 60))
    self.assertEqual(one.windowPosition(), QPoint(50, 60))
    self.assertFalse(one.positionAutomatic())
    one.requestWindowGeometry(0, QRect(30, 40, 200, 100))
    #  A size of nothing is no size: nothing is asked for.
    one.requestWindowGeometry(0, QRect(1, 2, 0, 0))
    self.settled(QRect(30, 40, 200, 100))
    self.assertEqual(told[0].topLeft(), QPoint(50, 60))
    self.assertEqual(told[-1], QRect(30, 40, 200, 100))
    self.assertIn(False, moved)
    one.requestWindowGeometry(
        STATE.WindowMaximized.value, QRect(0, 0, 300, 200))
    self.assertEqual(self.wait('state'), ['state', True, False])
    self.until(lambda: one.windowState() == STATE.WindowMaximized.value)
    one.sendClose()
    self.wait('close')

  def test_kept(self) -> None:
    """What the compositor keeps of a window, and tells of."""
    one = self.start()
    can = SURFACE.CapabilityFlag
    self.assertKept(
        one, 'capabilities', can.InteractiveMove,
        can.InteractiveMove | can.InteractiveResize)
    told = []  # type: List[int]
    one.frameMarginChanged.connect(lambda: told.append(1))
    one.setFrameMargins(QMargins(1, 2, 3, 4))
    one.setFrameMargins(QMargins(1, 2, 3, 4))
    self.assertEqual(self.margins(one), [1, 3, 2, 4])
    for at, side in enumerate(SIDES):
      getattr(one, 'setFrameMargin' + side.title())(10 + at)
      getattr(one, 'setFrameMargin' + side.title())(10 + at)
    self.assertEqual(self.margins(one), [10, 11, 12, 13])
    self.assertEqual(len(told), 5)
    del told[:]
    one.activeChanged.connect(lambda: told.append(one.active()))
    one.setActive(True)
    one.setActive(True)
    self.assertIs(
        self.server.defaultSeat().keyboardFocus(), one.surface())
    one.setActive(False)
    self.assertEqual(told, [True, False])

  @staticmethod
  def margins(one: Any) -> List[int]:
    """Gives the four margins of a frame, in the order of SIDES."""
    return [getattr(one, 'frameMargin' + side.title())() for side in SIDES]

  def test_parts_of_a_frame(self) -> None:
    """A frame keeps its nine parts, and tells of each."""
    one = CHROME()
    self.assertIsNone(one.titleBar())
    self.assertIsNone(one.shellSurfaceItem())
    self.held = [self.bar(9., 9.) for _ in range(18)]
    names = ['titleBar', *('%sResizeHandle' % each
                           for each in (*SIDES, *CORNERS))]
    for at, name in enumerate(names):
      self.assertKept(one, name, *self.held[2 * at:2 * at + 2], None)
    for at, name in enumerate(names):
      getattr(one, 'set%s%s' % (name[0].upper(), name[1:]))(self.held[at])
    #  None is in the place of another.
    self.assertEqual(
        [getattr(one, name)() for name in names], self.held[:9])
    self.assertEqual(one.maximizedRect(), QRect())
    self.assertKept(one, 'maximizedRect', QRect(1, 2, 30, 40))
    #  With no window there is no frame of one.
    one.setFrameMarginLeft(7)
    self.assertEqual(self.margins(one), [0, 0, 0, 0])
    self.assertEqual(
        (one.currentWindowState(), one.currentWindowFlags()),
        (0, CHROME().currentWindowFlags()))

  def test_framed(self) -> None:
    """The frame lies around the window: as wide as its parts are, or as
    the program says."""
    one = self.framed()
    self.assertIs(one.shellSurfaceItem(), self.item)
    self.assertEqual(one.currentWindowFlags(), self.top.windowFlags())
    self.assertEqual(one.maximizedRect(), QRect(0, 0, 640, 480))
    self.held = [self.bar(4., 40.), self.bar(6., 40.), self.bar(40., 3.),
                 self.bar(40., 5.), self.bar(40., 20.)]
    for side, part in zip(SIDES, self.held):
      getattr(one, 'set%sResizeHandle' % side.title())(part)
    one.setTitleBar(self.held[4])
    #  The title lies above the window as well, below the upper handle.
    #  Qt looks again at the parts as one of the four changes.
    self.held[0].setWidth(8.)
    self.assertEqual(self.margins(one), [8, 6, 23, 5])
    self.assertEqual(self.margins(self.top), [8, 6, 23, 5])
    self.top.requestWindowGeometry(0, QRect(100, 90, 200, 100))
    self.settled(QRect(100, 90, 200, 100))
    self.assertEqual(
        [one.x(), one.y(), one.width(), one.height()],
        [92., 67., 214., 128.])
    told = []  # type: List[int]
    one.frameMarginChanged.connect(lambda: told.append(1))
    for at, side in enumerate(SIDES):
      getattr(one, 'setFrameMargin' + side.title())(11 + at)
    self.assertEqual(self.margins(one), [11, 12, 13, 14])
    self.assertEqual(len(told), 4)
    self.assertEqual([one.x(), one.width()], [89., 223.])

  def test_states(self) -> None:
    """The buttons of a frame: as large as can be, away, and back."""
    one, states = self.framed(), []
    one.currentWindowStateChanged.connect(
        lambda: states.append(one.currentWindowState()))
    self.top.requestWindowGeometry(0, QRect(100, 90, 200, 100))
    self.settled(QRect(100, 90, 200, 100))
    one.setMaximizedRect(QRect(10, 20, 300, 200))
    one.setFrameMarginTop(15)
    one.toggleMaximized()
    self.assertEqual(self.wait('state'), ['state', True, False])
    #  The frame is within what a window may take, and the window in it.
    self.until(
        lambda: self.top.windowGeometry() == QRect(10, 35, 300, 185))
    one.toggleMaximized()
    self.assertEqual(self.wait('state'), ['state', False, False])
    self.until(
        lambda: self.top.windowGeometry() == QRect(100, 90, 200, 100))
    one.toggleFullScreen()
    self.assertEqual(self.wait('state'), ['state', False, True])
    self.until(
        lambda: self.top.windowGeometry() == QRect(0, 0, 640, 480))
    one.toggleFullScreen()
    self.until(
        lambda: self.top.windowGeometry() == QRect(100, 90, 200, 100))
    self.assertTrue(self.item.isVisible())
    one.toggleMinimized()
    self.assertFalse(self.item.isVisible())
    #  It asks the window how it stands, which the program has to say first.
    self.until(
        lambda: self.top.windowState() == STATE.WindowMinimized.value)
    one.toggleMinimized()
    self.assertTrue(self.item.isVisible())
    big, whole, small = (
        STATE.WindowMaximized.value, STATE.WindowFullScreen.value,
        STATE.WindowMinimized.value)
    self.assertEqual(states, [big, 0, whole, 0, small, 0])

  def test_in_use(self) -> None:
    """One window is the one in use: the shell sees to it that there is
    one."""
    one, other, told = self.framed(), CHROME(), []
    self.assertTrue(self.top.active())
    one.activated.connect(lambda: told.append('activated'))
    one.deactivated.connect(lambda: told.append('deactivated'))
    self.shell.registerChrome(other)
    self.assertFalse(self.top.active())
    self.shell.unregisterChrome(other)
    self.assertTrue(self.top.active())
    self.assertEqual(told, ['deactivated', 'activated'])
    #  The only one stays in use, whatever is said.
    del told[:]
    one.deactivate()
    self.assertTrue(self.top.active())
    self.assertEqual(sorted(told), ['activated', 'deactivated'])
    self.shell.unregisterChrome(one)
    one.deactivate()
    self.assertFalse(self.top.active())
    one.activate()
    self.assertTrue(self.top.active())

  def test_above_and_below(self) -> None:
    """The window goes above the others and below them, as the frame says
    or the program asks."""
    one, ground = self.framed(), self.window.contentItem()
    #  Qt looks at the windows alone, and passes over any other item.
    other = wayland.QWaylandQuickShellSurfaceItem(ground)

    def order() -> List[Any]:
      """Gives the two windows, the one below first."""
      return [each for each in ground.childItems()
              if each in (self.item, other)]

    self.assertEqual(order(), [self.item, other])
    for up, down in ((one.raise_, one.lower), (
        self.top.raiseRequested.emit, self.top.lowerRequested.emit)):
      up()
      self.assertEqual(order(), [other, self.item])
      down()
      self.assertEqual(order(), [self.item, other])

  def test_gone(self) -> None:
    """The frame hears that its program is gone."""
    one, told = self.framed(), []
    one.clientDestroyed.connect(lambda: told.append(1))
    self.server.destroyClientForSurface(self.top.surface())
    self.until(lambda: told)
    self.assertEqual([*self.server.clients()], [])

  def test_told_by_the_program(self) -> None:
    """Each signal without a word comes once, and comes alone."""
    for one, names in (
        (SURFACE(), (
            'surfaceChanged', 'windowFlagsChanged', 'windowStateChanged',
            'windowGeometryChanged', 'minimumSizeChanged',
            'maximumSizeChanged', 'positionAutomaticChanged', 'startMove',
            'frameMarginChanged', 'raiseRequested', 'lowerRequested',
            'activeChanged', 'capabilitiesChanged')),
        (CHROME(), (
            'shellSurfaceItemChanged', 'maximizedRectChanged',
            'titleBarChanged', 'windowMetaInfoChanged', 'activated',
            'deactivated', 'clientDestroyed', 'frameMarginChanged',
            *('%sResizeHandleChanged' % each
              for each in (*SIDES, *CORNERS))))):
      told = []  # type: List[str]
      for name in names:
        getattr(one, name).connect(lambda name=name: told.append(name))
      for name in names:
        getattr(one, name).emit()
      self.assertEqual(told, [*names])
    #  The state and the flags are told of together, by a third.
    frame, told = CHROME(), []
    frame.windowMetaInfoChanged.connect(lambda: told.append(1))
    frame.currentWindowStateChanged.emit()
    frame.currentWindowFlagsChanged.emit()
    self.assertEqual(told, [1, 1])
    one, edges = SURFACE(), []
    one.startResize.connect(edges.append)
    one.startResize.emit(Qt.Edge.LeftEdge | Qt.Edge.TopEdge)
    self.assertEqual(edges, [Qt.Edge.LeftEdge | Qt.Edge.TopEdge])
