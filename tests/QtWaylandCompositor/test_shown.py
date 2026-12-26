"""
TestShown is a Wayland compositor made in Python, and a program of its own
that it shows: 'tests/wayland_client.py'. By hand: the classes a compositor
works with have nothing to say until somebody has connected.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QMimeData, QPoint, QPointF, QRect, QRectF
from cutienator.QtCore import QSize, QSizeF, QTimer, Qt
from cutienator.QtGui import QColor, QGuiApplication, QImage, QWindow

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HERE = os.path.dirname(os.path.abspath(__file__))


class TestShown(KeptTest, InFolder):
  """QWaylandCompositor and what it works with."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where Qt has what both sides need."""
    super().setUpClass()
    if not sys.platform.startswith('linux'):
      raise SkipTest('Wayland is there on Linux')
    if 'QtWaylandCompositor' not in Rituals.getInstalledParts():
      raise SkipTest('QtWaylandCompositor is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """Makes the compositor, its screen and the shell, and has a program
    connect."""
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    from cutienator.QtWaylandCompositor import QWaylandOutput
    from cutienator.QtWaylandCompositor import QWaylandOutputMode
    from cutienator.QtWaylandCompositor import QWaylandXdgShell
    super().setUp()
    before = os.environ.get('XDG_RUNTIME_DIR')
    self.addCleanup(self.setRuntime, before)
    os.chmod(self.folder, 0o700)
    self.setRuntime(self.folder)
    self.copied = copied = []  # type: List[str]

    class Own(QWaylandCompositor):
      """Notes what the program copies."""

      def retainedSelectionReceived(self, data: QMimeData) -> None:
        """Notes its text."""
        copied.append(data.text())

    self.server = one = Own()
    one.setSocketName(b'charon')
    self.window = QWindow()
    self.window.resize(640, 480)
    self.output = QWaylandOutput(one, self.window)
    self.output.setManufacturer('Charon')
    self.output.setModel('boat')
    self.output.setPhysicalSize(QSize(320, 240))
    self.output.setSizeFollowsWindow(False)
    mode = QWaylandOutputMode(QSize(640, 480), 60000)
    self.output.addMode(mode, True)
    self.output.setCurrentMode(mode)
    self.shell = QWaylandXdgShell(one)
    self.made, self.said = [], []  # type: List[Any], List[Any]
    self.shell.toplevelCreated.connect(
        lambda top, surface: self.made.append((top, surface)))
    one.create()
    self.assertTrue(one.isCreated())
    #  A program draws again only once it is told that it was shown.
    self.beat = QTimer()
    self.beat.timeout.connect(self.show_)
    self.beat.start(10)
    self.start()

  def until(self, isDone: Callable[[], Any], seconds: float = 8.0) -> None:
    """Waits as any other test does, and not as long."""
    super().until(isDone, seconds)

  @staticmethod
  def setRuntime(folder: Any) -> None:
    """Says where the sockets of Wayland are."""
    if folder is None:
      os.environ.pop('XDG_RUNTIME_DIR', None)
    else:
      os.environ['XDG_RUNTIME_DIR'] = folder

  def show_(self) -> None:
    """Tells all that they were shown."""
    self.output.frameStarted()
    self.output.sendFrameCallbacks()

  def start(self) -> None:
    """Starts the program, and waits until its window has a picture. Only
    where Qt has nothing here to show it by is it no failure if it ends."""
    env = dict(os.environ, WAYLAND_DISPLAY='charon', QT_SCALE_FACTOR='1',
               QT_QPA_PLATFORM='wayland', QT_IM_MODULE='none',
               QT_WAYLAND_DISABLE_WINDOWDECORATION='1',
               QT_WAYLAND_SHELL_INTEGRATION='xdg-shell')
    env['PYTHONPATH'] = os.pathsep.join(
        os.path.abspath(each) if each else os.getcwd() for each in sys.path)
    path = os.path.join(HERE, os.pardir, 'wayland_client.py')
    errors = tempfile.TemporaryFile()
    self.addCleanup(errors.close)
    self.client = subprocess.Popen(
        [sys.executable, '-B', path], stdin=subprocess.PIPE,
        stdout=subprocess.PIPE, stderr=errors, env=env)
    self.rest = b''
    os.set_blocking(self.client.stdout.fileno(), False)
    self.until(lambda: self.client.poll() is not None or (
        self.made and self.made[0][1].surface().hasContent()), 60.0)
    if self.client.poll() is not None:
      errors.seek(0)
      said = errors.read().decode(errors='replace')
      if 'Could not find the Qt platform plugin "wayland"' in said:
        self.skipTest('no program can be shown by Wayland here')
      self.fail('the program ended with %d and said: %s' % (
          self.client.returncode, said[-2000:]))
    self.top, self.xdg = self.made[0]
    self.surface = self.xdg.surface()
    self.seat = self.server.defaultSeat()

  def tearDown(self) -> None:
    """The program goes, then the compositor."""
    self.client.stdin.close()
    try:
      self.until(lambda: self.client.poll() is not None)
    finally:
      self.client.kill()
      self.client.wait()
      self.client.stdout.close()
    self.until(lambda: not [*self.server.clients()])
    self.beat.stop()
    super().tearDown()

  def tell(self, words: str) -> None:
    """Tells the program to do something."""
    self.client.stdin.write((words + '\n').encode())
    self.client.stdin.flush()

  def hear(self) -> None:
    """Reads what the program has said."""
    data = self.client.stdout.read()
    if data:
      *lines, self.rest = (self.rest + data).split(b'\n')
      self.said.extend(json.loads(line) for line in lines)

  def wait(self, *words: Any) -> List[Any]:
    """Waits until the program says something that begins so."""
    found = []  # type: List[Any]

    def look() -> bool:
      """Looks through all it has said."""
      self.hear()
      found.extend(
          each for each in self.said if each[:len(words)] == [*words])
      return bool(found)

    try:
      self.until(look)
    except AssertionError:
      self.fail('it said %r, and not %r' % (self.said, words))
    del self.said[:self.said.index(found[0]) + 1]
    return found[0]

  def view(self) -> Any:
    """Gives a view of the window, with its newest picture."""
    from cutienator.QtWaylandCompositor import QWaylandView
    one = QWaylandView()
    one.setSurface(self.surface)
    one.setOutput(self.output)
    return one

  def test_who(self) -> None:
    """Who has connected."""
    from cutienator.QtWaylandCompositor import QWaylandClient
    one, = self.server.clients()
    self.assertIs(self.surface.client(), one)
    self.assertIs(one.compositor(), self.server)
    self.assertEqual(one.processId(), self.client.pid)
    self.assertEqual((one.userId(), one.groupId()),
                     (os.getuid(), os.getgid()))
    self.assertIs(QWaylandClient.fromWlClient(
        self.server, one.client()), one)
    self.assertEqual(self.surface.waylandClient(), one.client())
    self.assertIn(self.surface, [*self.server.surfacesForClient(one)])
    self.assertIn(self.surface, [*self.server.surfaces()])
    self.assertEqual(bytes(self.server.socketName()), b'charon')
    kinds = QWaylandClient.TextInputProtocol
    one.setTextInputProtocols(kinds.TextInputV3)
    self.assertEqual(one.textInputProtocols(), kinds.TextInputV3)

  def test_sent_away(self) -> None:
    """One is let go, and its program ends."""
    gone = []
    self.server.surfaceAboutToBeDestroyed.connect(gone.append)
    one, = self.server.clients()
    self.server.destroyClient(one)
    self.until(lambda: self.client.poll() is not None)
    self.assertEqual([*self.server.clients()], [])
    self.assertGreaterEqual(len(gone), 1)

  def test_surface(self) -> None:
    """What the window is, seen from here."""
    from cutienator.QtWaylandCompositor import QWaylandSurface
    from cutienator.QtWaylandCompositor import QWaylandXdgToplevel
    one = self.surface
    self.assertTrue(one.isInitialized())
    self.assertFalse(one.isDestroyed())
    self.assertFalse(one.isCursorSurface())
    self.assertFalse(one.inhibitsIdle())
    self.assertIs(one.compositor(), self.server)
    self.assertEqual(one.bufferSize(), QSize(120, 80))
    self.assertEqual(one.destinationSize(), QSize(120, 80))
    self.assertEqual(one.sourceGeometry(), QRectF(0, 0, 120, 80))
    self.assertEqual(one.bufferScale(), 1)
    self.assertEqual(one.origin(), QWaylandSurface.Origin.OriginTopLeft)
    self.assertEqual(one.contentOrientation(),
                     Qt.ScreenOrientation.PrimaryOrientation)
    self.assertIsInstance(one.isOpaque(), bool)
    self.assertTrue(one.inputRegionContains(QPoint(5, 5)))
    self.assertFalse(one.inputRegionContains(QPointF(500.0, 5.0)))
    self.assertIs(QWaylandSurface.fromResource(one.resource()), one)
    self.assertEqual(bytes(one.role().name()), b'xdg_toplevel')
    self.assertEqual(bytes(QWaylandXdgToplevel.role().name()),
                     b'xdg_toplevel')
    self.assertEqual([*one.views()], [])
    view, other = self.view(), self.view()
    self.assertEqual(len(one.views()), 2)
    self.assertIs(one.primaryView(), view)
    other.setPrimary()
    self.assertTrue(other.isPrimary())
    self.assertIs(one.primaryView(), other)
    one.setPrimaryView(view)
    self.assertTrue(view.isPrimary())
    self.assertEqual(view.surfaceResource(), one.resource())
    self.assertIs(view.output(), self.output)
    view.setSurface(None)
    self.assertEqual([*one.views()], [other])
    self.assertIsNotNone(one.inputMethodControl())

  def test_picture(self) -> None:
    """The very colors the program has drawn."""
    from cutienator.QtWaylandCompositor import QWaylandBufferRef
    from cutienator.QtWaylandCompositor import QWaylandSurfaceGrabber
    view, damage = self.view(), []
    self.surface.damaged.connect(
        lambda region: damage.append(region.boundingRect()))
    self.tell('color #1428c8')
    self.until(lambda: damage)
    self.assertTrue(view.advance())
    held = view.currentBuffer()
    self.assertTrue(held.hasBuffer() and held.hasContent())
    self.assertFalse(held.isNull() or held.isDestroyed())
    self.assertFalse(held.hasProtectedContent())
    self.assertTrue(held.isSharedMemory())
    self.assertEqual(held.size(), QSize(120, 80))
    self.assertEqual(held.bufferType().name, 'BufferType_SharedMemory')
    self.assertNotEqual(held.wl_buffer(), None)
    picture = held.image()
    self.assertEqual(picture.size(), QSize(120, 80))
    self.assertEqual(picture.pixelColor(60, 40), QColor(20, 40, 200))
    self.assertTrue(QWaylandBufferRef(held) == held)
    self.assertFalse(QWaylandBufferRef() == held)
    self.assertFalse(view.currentDamage().isEmpty())
    #  Nothing new has come since.
    self.assertFalse(view.advance())
    view.setBufferLocked(True)
    self.assertTrue(view.isBufferLocked())
    self.assertFalse(view.advance())
    view.setBufferLocked(False)
    given, failed = [], []
    grabber = QWaylandSurfaceGrabber(self.surface)
    self.assertIs(grabber.surface(), self.surface)
    grabber.success.connect(lambda image: given.append(QImage(image)))
    grabber.failed.connect(failed.append)
    grabber.grab()
    self.until(lambda: given or failed)
    self.assertEqual(failed, [])
    self.assertEqual(given[0].pixelColor(3, 3), QColor(20, 40, 200))
    view.discardCurrentBuffer()
    self.assertFalse(view.currentBuffer().hasBuffer())

  def test_toplevel(self) -> None:
    """What the window calls itself, and what it is told to be."""
    from cutienator.QtWaylandCompositor import QWaylandXdgSurface
    top, told = self.top, []
    self.assertEqual(top.title(), 'hay')
    self.assertEqual(top.appId(), 'test.charon.client')
    self.assertEqual(top.minSize(), QSize(60, 50))
    self.assertEqual(top.maxSize(), QSize(600, 500))
    self.assertIsNone(top.parentToplevel())
    self.assertFalse(top.isModal())
    self.assertIs(top.xdgSurface(), self.xdg)
    self.assertIs(self.xdg.toplevel(), top)
    self.assertIsNone(self.xdg.popup())
    self.assertIs(self.xdg.shell(), self.shell)
    self.assertEqual(self.xdg.windowType(), Qt.WindowType.Window)
    self.assertEqual(self.xdg.windowGeometry(), QRect(0, 0, 120, 80))
    self.assertIsNone(QWaylandXdgSurface.fromResource(None))
    top.titleChanged.connect(lambda: told.append(top.title()))
    self.tell('title stack')
    self.until(lambda: told)
    self.assertEqual(told, ['stack'])
    states = type(top).State
    top.sendConfigure(QSize(200, 100), [states.ActivatedState])
    self.assertEqual(self.wait('size', 200), ['size', 200, 100])
    self.until(top.activated)
    self.assertEqual([*top.states()], [states.ActivatedState])
    top.sendMaximized(QSize(300, 200))
    self.assertEqual(self.wait('state'), ['state', True, False])
    self.until(top.maximized)
    top.sendUnmaximized(QSize(150, 90))
    self.assertEqual(self.wait('state'), ['state', False, False])
    self.until(lambda: not top.maximized())
    top.sendFullscreen(QSize(400, 300))
    self.assertEqual(self.wait('state'), ['state', False, True])
    self.until(top.fullscreen)
    top.sendConfigure(QSize(200, 100), [])
    self.assertEqual(self.wait('state'), ['state', False, False])
    top.sendResizing(QSize(210, 110))
    self.until(top.resizing)
    self.assertEqual(
        top.sizeForResize(QSizeF(100.0, 80.0), QPointF(10.0, 5.0),
                          Qt.Edge.RightEdge | Qt.Edge.BottomEdge),
        QSize(110, 85))
    top.sendClose()
    self.wait('close')

  def test_asked_for(self) -> None:
    """What the window asks to be."""
    top, asked, size = self.top, [], QSize(300, 200)

    def answer(name: str, *args: Any) -> Any:
      """Gives what notes the wish, and grants it."""

      def granted(*_: Any) -> None:
        """Notes it, and tells the program that it is so."""
        asked.append(name)
        if args:
          getattr(top, args[0])(size)

      return granted

    top.setMaximized.connect(answer('setMaximized', 'sendMaximized'))
    top.unsetMaximized.connect(answer('unsetMaximized', 'sendUnmaximized'))
    top.setFullscreen.connect(answer('setFullscreen', 'sendFullscreen'))
    top.unsetFullscreen.connect(
        answer('unsetFullscreen', 'sendUnmaximized'))
    top.setMinimized.connect(answer('setMinimized'))
    for word, wanted, states in (
        ('showMaximized', 'setMaximized', [True, False]),
        ('showNormal', 'unsetMaximized', [False, False]),
        ('showFullScreen', 'setFullscreen', [False, True]),
        ('showNormal', 'unsetFullscreen', [False, False]),
        ('showMinimized', 'setMinimized', None)):
      del asked[:]
      self.tell('state ' + word)
      self.until(lambda: wanted in asked)
      if states is not None:
        self.until(lambda: [top.maximized(), top.fullscreen()] == states)

  def test_answers(self) -> None:
    """A program that still listens answers."""
    heard, (client, ) = [], self.server.clients()
    self.shell.pong.connect(heard.append)
    number = self.shell.ping(client)
    self.until(lambda: heard)
    self.assertEqual(heard, [number])
    self.assertGreater(self.server.nextSerial(), number)

  def test_mouse(self) -> None:
    """The mouse, from here to the program."""
    seat, view, left = self.seat, self.view(), Qt.MouseButton.LeftButton
    changed = []
    seat.mouseFocusChanged.connect(lambda new, old: changed.append(new))
    seat.sendMouseMoveEvent(view, QPointF(12.0, 34.0), QPointF(112.0, 134.0))
    self.assertEqual(self.wait('move')[1:3], [12.0, 34.0])
    self.assertEqual(changed, [view])
    self.assertIs(seat.mouseFocus(), view)
    pointer = seat.pointer()
    self.assertIs(pointer.seat(), seat)
    self.assertIs(pointer.compositor(), self.server)
    self.assertIs(pointer.mouseFocus(), view)
    self.assertEqual(pointer.currentLocalPosition(), QPointF(12.0, 34.0))
    self.assertEqual(pointer.currentSpacePosition(), QPointF(112.0, 134.0))
    self.assertNotEqual(pointer.focusResource(), None)
    seat.sendMousePressEvent(left)
    self.assertEqual(
        self.wait('press'), ['press', 12.0, 34.0, 'LeftButton'])
    self.assertTrue(pointer.isButtonPressed())
    seat.sendMouseReleaseEvent(left)
    self.assertEqual(self.wait('release')[3], 'LeftButton')
    self.assertFalse(pointer.isButtonPressed())
    seat.sendMouseWheelEvent(Qt.Orientation.Vertical, 120)
    self.assertEqual(self.wait('wheel'), ['wheel', 0, 120])
    self.assertGreater(pointer.sendMousePressEvent(left), 0)
    self.wait('press')
    self.assertGreater(pointer.sendMouseReleaseEvent(left), 0)
    self.wait('release')
    pointer.sendMouseMoveEvent(view, QPointF(1.0, 2.0), QPointF(1.0, 2.0))
    self.assertEqual(self.wait('move', 1.0)[1:3], [1.0, 2.0])
    self.assertEqual(type(pointer).toWaylandButton(left), 0x110)
    seat.setMouseFocus(None)
    self.assertIsNone(seat.mouseFocus())

  def test_keys(self) -> None:
    """The keys, from here to the program."""
    seat, keys = self.seat, self.seat.keyboard()
    seat.keymap().setLayout('us')
    self.assertTrue(seat.setKeyboardFocus(self.surface))
    self.assertIs(seat.keyboardFocus(), self.surface)
    self.assertIs(keys.focus(), self.surface)
    self.assertIs(keys.focusClient(), self.surface.client())
    self.assertIs(keys.seat(), seat)
    self.assertIs(keys.compositor(), self.server)
    self.assertKept(keys, 'repeatRate', 0, 30)
    self.assertKept(keys, 'repeatDelay', 300, 500)
    keys.setRepeatRate(0)
    code = keys.keyToScanCode(Qt.Key.Key_A.value)
    self.assertGreater(code, 0)
    seat.sendKeyPressEvent(code)
    self.assertEqual(self.wait('key'), ['key', Qt.Key.Key_A.value, 'a'])
    seat.sendKeyReleaseEvent(code)
    self.wait('key up', Qt.Key.Key_A.value)
    keys.sendKeyPressEvent(code)
    self.wait('key')
    keys.sendKeyReleaseEvent(code)
    self.wait('key up')
    seat.sendKeyEvent(Qt.Key.Key_B.value, True)
    self.assertEqual(self.wait('key'), ['key', Qt.Key.Key_B.value, 'b'])
    seat.sendKeyEvent(Qt.Key.Key_B.value, False)
    self.wait('key up', Qt.Key.Key_B.value)
    self.assertTrue(seat.setKeyboardFocus(None))
    self.assertIsNone(keys.focus())

  def test_fingers(self) -> None:
    """A finger, from here to the program."""
    seat, client = self.seat, self.surface.client()
    self.assertIs(seat.touch().seat(), seat)
    self.assertIs(seat.touch().compositor(), self.server)
    self.assertGreater(seat.sendTouchPointPressed(
        self.surface, 1, QPointF(10.0, 20.0)), 0)
    seat.sendTouchFrameEvent(client)
    self.assertEqual(self.wait('TouchBegin')[1][0][:2], [10.0, 20.0])
    seat.sendTouchPointMoved(self.surface, 1, QPointF(15.0, 25.0))
    seat.sendTouchFrameEvent(client)
    self.assertEqual(self.wait('TouchUpdate')[1][0][:2], [15.0, 25.0])
    seat.sendTouchPointReleased(self.surface, 1, QPointF(15.0, 25.0))
    seat.sendTouchFrameEvent(client)
    self.wait('TouchEnd')
    touch, state = seat.touch(), Qt.TouchPointState.TouchPointPressed
    touch.sendTouchPointEvent(self.surface, 2, QPointF(3.0, 4.0), state)
    touch.sendFrameEvent(client)
    self.assertEqual(self.wait('TouchBegin')[1][0][:2], [3.0, 4.0])
    touch.sendCancelEvent(client)
    self.wait('TouchCancel')

  def test_taken_and_given(self) -> None:
    """A text the program copies, and one it pastes."""
    server = self.server
    server.setRetainedSelectionEnabled(True)
    self.assertTrue(server.retainedSelectionEnabled())
    self.focus()
    self.tell('copy needle')
    self.until(lambda: self.copied)
    self.assertEqual(self.copied, ['needle'])
    data = QMimeData()
    data.setText('from here')
    server.overrideSelection(data)

    def paste() -> bool:
      """Asks until the program has heard of it."""
      self.tell('paste')
      return self.wait('pasted')[1] == 'from here'

    self.until(paste)

  def focus(self) -> Any:
    """Has the mouse press in the window, which then is the one in use."""
    view = self.view()
    self.seat.setKeyboardFocus(self.surface)
    self.seat.sendMouseMoveEvent(view, QPointF(5.0, 5.0), QPointF(5.0, 5.0))
    self.seat.sendMousePressEvent(Qt.MouseButton.LeftButton)
    self.wait('press')
    self.seat.sendMouseReleaseEvent(Qt.MouseButton.LeftButton)
    self.wait('release')
    return view

  def test_menu(self) -> None:
    """A menu of the program, and where it is to be."""
    come = []
    self.shell.popupCreated.connect(
        lambda popup, surface: come.append((popup, surface)))
    self.focus()
    self.tell('menu')
    self.until(lambda: come and come[0][1].surface().hasContent())
    popup, surface = come[0]
    self.assertIs(popup.xdgSurface(), surface)
    self.assertIs(surface.popup(), popup)
    self.assertIsNone(surface.toplevel())
    self.assertIs(popup.parentXdgSurface(), self.xdg)
    self.assertEqual(surface.windowType(), Qt.WindowType.Popup)
    self.assertEqual(bytes(type(popup).role().name()), b'xdg_popup')
    size = popup.positionerSize()
    self.assertTrue(size.isValid())
    place = popup.unconstrainedPosition()
    self.assertEqual(popup.configuredGeometry().size(), size)
    self.assertEqual(popup.configuredGeometry().topLeft(), place)
    self.assertTrue(popup.anchorRect().isValid())
    for name in ('anchorEdges', 'gravityEdges'):
      self.assertIsNotNone(getattr(popup, name)())
    for name in ('slideConstraints', 'flipConstraints', 'resizeConstraints'):
      self.assertIsNotNone(getattr(popup, name)())
    self.assertIsInstance(popup.offset(), QPoint)
    popup.sendConfigure(QRect(QPoint(7, 8), size))
    self.until(lambda: popup.configuredGeometry().topLeft() == QPoint(7, 8))
    popup.sendPopupDone()
    self.wait('menu gone')

  def test_carried(self) -> None:
    """A text the program takes along, and lets fall in its window."""
    drag, begun = self.seat.drag(), []
    self.assertIs(drag.seat(), self.seat)
    self.assertFalse(drag.visible())
    drag.dragStarted.connect(lambda: begun.append(1))
    view = self.view()
    self.seat.setKeyboardFocus(self.surface)
    self.tell('drag needle')
    self.tell('screen')
    self.wait('screen')
    self.seat.sendMouseMoveEvent(view, QPointF(5.0, 5.0), QPointF(5.0, 5.0))
    self.seat.sendMousePressEvent(Qt.MouseButton.LeftButton)
    self.until(lambda: begun)
    self.assertIs(drag.origin(), self.surface)
    self.until(lambda: drag.visible())
    self.assertIsNotNone(drag.icon())
    drag.dragMove(self.surface, QPointF(20.0, 30.0))
    self.assertEqual(self.wait('enter'), ['enter', 'needle'])
    drag.dragMove(self.surface, QPointF(40.0, 30.0))
    self.until(self.beaten(5))
    drag.drop()
    self.assertEqual(self.wait('drop')[:2], ['drop', 'needle'])
    self.assertEqual(self.wait('dragged'), ['dragged', 'CopyAction'])
    self.assertFalse(drag.visible())

  def beaten(self, times: int) -> Any:
    """Gives what is so once the program had time to answer."""
    left = [times]

    def look() -> bool:
      """Counts down."""
      left[0] -= 1
      return left[0] < 0

    return look

  def test_cursor(self) -> None:
    """The picture the program wants at the mouse."""
    come = []
    self.seat.cursorSurfaceRequested.connect(
        lambda surface, x, y, client: come.append((surface, x, y, client)))
    self.tell('cursor #00ff00')
    self.focus()
    self.until(lambda: come and come[-1][1:3] == (3, 4))
    surface = come[-1][0]
    self.assertIs(come[-1][3], self.surface.client())
    self.assertIsNot(surface, self.surface)
    surface.markAsCursorSurface(True)
    self.assertTrue(surface.isCursorSurface())

  def test_screen(self) -> None:
    """What the program knows of what it is shown on."""
    from cutienator.QtWaylandCompositor import QWaylandOutput
    one, client = self.output, self.surface.client()
    self.tell('screen')
    self.assertEqual(self.wait('screen'), [
        'screen', 'Charon', 'boat', 640, 480, 60, 1.0, 320])
    self.assertIs(self.server.defaultOutput(), one)
    self.assertIs(self.server.outputFor(self.window), one)
    self.assertEqual([*self.server.outputs()], [one])
    self.assertIs(one.window(), self.window)
    self.assertIs(one.compositor(), self.server)
    resource = one.resourceForClient(client)
    self.assertIs(QWaylandOutput.fromResource(resource), one)
    self.assertEqual(one.geometry(), QRect(0, 0, 640, 480))
    self.assertEqual(one.currentMode().refreshRate(), 60000)
    self.assertIn(one.currentMode(), [*one.modes()])
    one.surfaceEnter(self.surface)
    one.surfaceLeave(self.surface)
    one.update()
