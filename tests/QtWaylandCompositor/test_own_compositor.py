"""
TestOwnCompositor has a program write the parts of a compositor itself, the
seat with its devices, the screen and the item that shows a window, and
hand on to Qt what comes to them. By hand: Charon makes no class of a
program, and these have nothing to do until somebody has connected.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import signal
import socket
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QEvent, QMimeData, QPointF, QSize, QUrl, Qt
from cutienator.QtGui import QColor, QEventPoint, QInputDevice, QKeyEvent
from cutienator.QtGui import QPointingDevice, QPointingDeviceUniqueId
from cutienator.QtGui import QTouchEvent, QWindow

from tests.wayland_server import WaylandServer

for part in ('QtWaylandCompositor', 'QtQuick'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtQuick import QQuickWindow  # noqa: E402
from cutienator import QtWaylandCompositor as wayland  # noqa: E402

FREE, LEFT = Qt.KeyboardModifier.NoModifier, Qt.MouseButton.LeftButton


def handing(base: Any, notes: List[Any], *names: str) -> Any:
  """Gives a class built on one of Qt's that writes the functions named,
  notes each call with its arguments and hands it on."""

  def write(name: str) -> Any:
    """Gives the function for a name."""

    def own(self, *args: Any) -> Any:
      """Notes the call, and hands it on."""
      notes.append((name, *args))
      return getattr(super(made, self), name)(*args)

    own.__name__ = name
    return own

  space = {name: write(name) for name in names}
  space.update({'__module__': __name__,
                '__qualname__': 'Own%s' % base.__name__})
  made = type(base)('Own%s' % base.__name__, (base,), space)
  return made


class TestOwnCompositor(WaylandServer):
  """QWaylandCompositor, QWaylandSeat and what a program makes of them."""

  def serve(self, one: Any, output: Any = None) -> None:
    """Has a compositor begin, with a screen and a shell."""
    self.server, self.made = one, []  # type: Any, List[Any]
    one.setSocketName(b'charon-mine')
    if output is None:
      self.window = QWindow()
      self.window.resize(640, 480)
      output = wayland.QWaylandOutput(one, self.window)
    self.output = output
    self.shell = wayland.QWaylandXdgShell(one)
    self.shell.toplevelCreated.connect(
        lambda top, surface: self.made.append(surface))
    one.create()
    self.showOn(output)

  def show_(self, **more: str) -> Any:
    """Has the program show its window, and gives its surface."""
    self.startProgram(self.server, 'xdg-shell', **more)
    self.untilShown(
        lambda: self.made and self.made[0].surface().hasContent())
    return self.made[0].surface()

  def view(self, surface: Any) -> Any:
    """Gives a view of a window."""
    one = wayland.QWaylandView()
    one.setSurface(surface)
    one.setOutput(self.output)
    return one

  @staticmethod
  def touching(state: Any, kind: Any) -> QTouchEvent:
    """Gives the event of one finger. Its place in the window is that at
    the upper left: only Qt itself says another, as it brings an event to
    a window."""
    at = QPointF(10., 20.)
    device = QPointingDevice(
        'glass', 8, QInputDevice.DeviceType.TouchScreen,
        QPointingDevice.PointerType.Finger,
        QInputDevice.Capability.Position, 5, 1, '',
        QPointingDeviceUniqueId())
    return QTouchEvent(kind, device, FREE, [QEventPoint(1, state, at, at)])

  def test_asked_for_its_parts(self) -> None:
    """Qt asks the compositor for a seat, and for the devices of one; what
    it hands on is Qt's own."""
    notes = []  # type: List[Any]
    names = ('createSeat', 'createPointerDevice', 'createKeyboardDevice',
             'createTouchDevice')
    self.serve(handing(
        wayland.QWaylandCompositor, notes, 'create', *names)())
    seat = self.server.defaultSeat()
    self.assertEqual(notes[:2], [('create',), ('createSeat',)])
    self.assertEqual(sorted(name for name, _ in notes[2:]),
                     ['createKeyboardDevice', 'createPointerDevice',
                      'createTouchDevice'])
    self.assertEqual([one for _, one in notes[2:]], [seat] * 3)
    for one, kind in (
        (seat, 'Seat'), (seat.pointer(), 'Pointer'),
        (seat.keyboard(), 'Keyboard'), (seat.touch(), 'Touch')):
      self.assertIs(type(one), getattr(wayland, 'QWayland' + kind))
      self.assertIs(one.compositor(), self.server)

  def test_own_devices(self) -> None:
    """A seat of the program with devices of the program: what comes to
    them reaches the window."""
    notes = []  # type: List[Any]
    seat_, mouse, keys, glass = (
        handing(wayland.QWaylandSeat, notes, 'isOwner'),
        handing(wayland.QWaylandPointer, notes, 'sendMouseWheelEvent'),
        handing(wayland.QWaylandKeyboard, notes, 'setFocus'),
        handing(wayland.QWaylandTouch, notes, 'sendFullTouchEvent'))

    class Own(wayland.QWaylandCompositor):
      """Makes all of them itself."""

      def createSeat(self) -> Any:
        """The seat."""
        held.append(seat_(self))
        return held[-1]

      def createPointerDevice(self, seat: Any) -> Any:
        """The mouse."""
        held.append(mouse(seat))
        return held[-1]

      def createKeyboardDevice(self, seat: Any) -> Any:
        """The keys."""
        held.append(keys(seat))
        return held[-1]

      def createTouchDevice(self, seat: Any) -> Any:
        """The glass."""
        held.append(glass(seat))
        return held[-1]

    held = []  # type: List[Any]
    self.serve(Own())
    seat, one = held[0], self.server.defaultSeat()
    self.assertIs(one, seat)
    self.assertTrue(seat.isInitialized())
    self.assertEqual(len(held), 4)
    for each in (seat.pointer(), seat.keyboard(), seat.touch()):
      self.assertIn(each, held)
    #  Whose event is it? Qt asks each seat, and its own says yes.
    event = QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_A.value, FREE, 'a')
    self.assertIs(self.server.seatFor(event), seat)
    self.assertEqual(notes, [('isOwner', event)])
    del notes[:]
    surface = self.show_()
    view = self.view(surface)
    self.assertTrue(seat.setKeyboardFocus(surface))
    self.assertIn(('setFocus', surface), notes)
    self.assertIs(seat.keyboard().focus(), surface)
    seat.sendMouseMoveEvent(view, QPointF(12., 34.), QPointF(12., 34.))
    self.wait('move')
    seat.sendMouseWheelEvent(Qt.Orientation.Vertical, 240)
    self.assertEqual(self.wait('wheel'), ['wheel', 0, 240])
    self.assertIn(
        ('sendMouseWheelEvent', Qt.Orientation.Vertical, 240), notes)
    states, kinds = QEventPoint.State, QEvent.Type
    press = self.touching(states.Pressed, kinds.TouchBegin)
    seat.sendFullTouchEvent(surface, press)
    self.assertEqual(self.wait('TouchBegin')[1][0][2], 'Pressed')
    self.assertIn(('sendFullTouchEvent', surface, press), notes)
    seat.sendFullTouchEvent(
        surface, self.touching(states.Released, kinds.TouchEnd))
    self.wait('TouchEnd')

  def test_own_beginning(self) -> None:
    """A seat of the program that hears as it begins, and hands it on, has
    its devices as any other."""
    #  It had none until 2026-12-26 (P350).
    notes, held = [], []  # type: List[Any], List[Any]
    kind = handing(wayland.QWaylandSeat, notes, 'initialize')

    class Own(wayland.QWaylandCompositor):
      """Makes the seat itself."""

      def createSeat(self) -> Any:
        """The seat."""
        held.append(kind(self))
        return held[-1]

    self.serve(Own())
    self.assertEqual(notes, [('initialize',)])
    self.assertTrue(held[0].isInitialized())
    self.assertIsNotNone(held[0].pointer())
    self.assertIsNotNone(held[0].touch())

  def test_devices_of_qt(self) -> None:
    """The same devices as Qt makes them, asked by themselves."""
    self.serve(wayland.QWaylandCompositor())
    surface, seat = self.show_(), self.server.defaultSeat()
    mouse, keys, glass = seat.pointer(), seat.keyboard(), seat.touch()
    #  Of all the program has here one thing is this seat.
    found = [type(seat).fromSeatResource(each)
             for each in self.resources(surface.client())]
    self.assertEqual([each for each in found if each is not None], [seat])
    self.assertGreater(len(found), 1)
    self.assertTrue(seat.isOwner(QKeyEvent(
        QEvent.Type.KeyPress, Qt.Key.Key_A.value, FREE, 'a')))
    focus = []  # type: List[Any]
    keys.focusChanged.connect(focus.append)
    keys.setFocus(surface)
    self.assertIs(keys.focus(), surface)
    keys.setFocus(None)
    self.assertIsNone(keys.focus())
    self.assertEqual(focus, [surface, None])
    told = []  # type: List[Any]
    mouse.outputChanged.connect(lambda: told.append(mouse.output()))
    before = mouse.output()
    mouse.setOutput(None)
    mouse.setOutput(self.output)
    mouse.setOutput(self.output)
    self.assertIs(mouse.output(), self.output)
    self.assertEqual(
        told, [None, self.output] if before is not None else [self.output])
    seat.sendMouseMoveEvent(
        self.view(surface), QPointF(1., 2.), QPointF(1., 2.))
    self.wait('move')
    mouse.sendMouseWheelEvent(Qt.Orientation.Horizontal, 120)
    self.assertEqual(self.wait('wheel'), ['wheel', 120, 0])
    states, kinds = QEventPoint.State, QEvent.Type
    glass.sendFullTouchEvent(
        surface, self.touching(states.Pressed, kinds.TouchBegin))
    self.assertEqual(self.wait('TouchBegin')[1], [[0., 0., 'Pressed']])
    glass.sendFullTouchEvent(
        surface, self.touching(states.Pressed, kinds.TouchCancel))
    self.wait('TouchCancel')

  def test_copied_and_grabbed(self) -> None:
    """What the program copies, and its picture, go through the
    compositor."""
    notes = []  # type: List[Any]
    self.serve(handing(wayland.QWaylandCompositor, notes, 'grabSurface',
                       'retainedSelectionReceived')())
    surface, seat = self.show_(), self.server.defaultSeat()
    self.server.setRetainedSelectionEnabled(True)
    view = self.view(surface)
    grabber, given = wayland.QWaylandSurfaceGrabber(surface), []
    grabber.success.connect(
        lambda image: given.append(image.pixelColor(60, 40)))
    grabber.grab()
    self.until(lambda: given)
    self.assertEqual(given, [QColor(200, 40, 10)])
    self.assertEqual((notes[0][0], notes[0][1]), ('grabSurface', grabber))
    self.assertEqual(notes[0][2].size(), QSize(120, 80))
    del notes[:]
    #  Only who has the keys may copy, after a press.
    seat.setKeyboardFocus(surface)
    seat.sendMouseMoveEvent(view, QPointF(5., 5.), QPointF(5., 5.))
    seat.sendMousePressEvent(LEFT)
    self.wait('press')
    seat.sendMouseReleaseEvent(LEFT)
    self.wait('release')
    self.tell('copy needle')
    self.until(lambda: notes)
    name, data = notes[0]
    self.assertEqual(name, 'retainedSelectionReceived')
    self.assertIsInstance(data, QMimeData)
    self.assertEqual(data.text(), 'needle')

  def test_own_screen(self) -> None:
    """A screen of the program, for windows and for items of QtQuick: told
    to, it has its window drawn anew."""

    class Window(QWindow):
      """Notes that it is to be drawn."""

      def event(self, event: Any) -> bool:
        """Notes it, and hands it on."""
        if event.type() == QEvent.Type.UpdateRequest:
          drawn.append(1)
        return super().event(event)

    drawn, second = [], QQuickWindow()  # type: List[int], Any
    second.afterRendering.connect(lambda: drawn.append(1))

    def isBusy() -> bool:
      """Whether one is drawn within a moment in which nobody asks."""
      del drawn[:]
      for _ in range(20):
        self.app.processEvents()
      return bool(drawn)

    for base, window, server in (
        (wayland.QWaylandOutput, Window(), wayland.QWaylandCompositor()),
        (wayland.QWaylandQuickOutput, second,
         wayland.QWaylandQuickCompositor())):
      with self.subTest(base=base.__name__):
        notes = []  # type: List[Any]
        window.resize(640, 480)
        one = handing(base, notes, 'initialize', 'update')(server, window)
        server.setSocketName(b'charon-' + base.__name__.encode())
        server.create()
        self.until(lambda: notes)
        self.assertEqual(notes, [('initialize',)])
        self.assertIs(server.defaultOutput(), one)
        window.show()
        self.addCleanup(window.hide)
        self.until(window.isExposed)
        self.until(lambda: not isBusy())
        one.update()
        self.assertIn(('update',), notes)
        self.until(lambda: drawn)

  def test_done_as_by_qml(self) -> None:
    """A compositor that is told what QML tells one begins as it hears that
    it is done, by the 'create' of the program."""
    notes = []  # type: List[Any]
    one = handing(wayland.QWaylandQuickCompositor, notes, 'create',
                  'classBegin', 'componentComplete')()
    one.setSocketName(b'charon-done')
    one.classBegin()
    self.assertFalse(one.isCreated())
    one.componentComplete()
    self.assertTrue(one.isCreated())
    self.assertEqual(
        notes, [('classBegin',), ('componentComplete',), ('create',)])
    self.assertTrue(
        os.path.exists(os.path.join(self.folder, 'charon-done')))

  def test_own_item(self) -> None:
    """An item of the program shows the window, in its very color, and
    takes the keys for it."""
    notes = []  # type: List[Any]
    server = handing(wayland.QWaylandQuickCompositor, notes, 'create',
                     'grabSurface', 'classBegin', 'componentComplete')()
    server.classBegin()
    self.window = QQuickWindow()
    self.window.resize(640, 480)
    output = wayland.QWaylandQuickOutput(server, self.window)
    self.serve(server, output)
    server.componentComplete()
    self.assertEqual({each[0] for each in notes},
                     {'classBegin', 'create', 'componentComplete'})
    surface = self.show_()
    one = handing(wayland.QWaylandQuickItem, notes, 'takeFocus',
                  'updatePaintNode')(self.window.contentItem())
    one.setOutput(output)
    one.setSurface(surface)
    one.setPosition(QPointF(50., 60.))
    del notes[:]
    one.takeFocus()
    seat = server.defaultSeat()
    self.assertEqual(notes[0][0], 'takeFocus')
    self.assertIs(seat.keyboardFocus(), surface)
    seat.setKeyboardFocus(None)
    one.takeFocus(seat)
    self.assertIs(seat.keyboardFocus(), surface)
    self.window.show()
    picture = []  # type: List[Any]

    def shown() -> bool:
      """Whether the color of the program is there."""
      picture[:] = [self.window.grabWindow()]
      return picture[0].pixelColor(110, 100) == QColor(200, 40, 10)

    self.until(shown)
    self.assertNotEqual(picture[0].pixelColor(40, 40), QColor(200, 40, 10))
    self.assertIn('updatePaintNode', [each[0] for each in notes])
    grabber, given = wayland.QWaylandSurfaceGrabber(surface), []
    grabber.success.connect(
        lambda image: given.append(image.pixelColor(60, 40)))
    grabber.grab()
    self.until(lambda: given)
    self.assertEqual(given, [QColor(200, 40, 10)])
    self.assertIn('grabSurface', [each[0] for each in notes])
    self.window.hide()

  def test_own_surface(self) -> None:
    """The program makes the surface that somebody asks for, and hears as
    it goes."""
    server, kept = wayland.QWaylandCompositor(), []

    def make(client: Any, number: int, version: int) -> None:
      """Makes one."""
      kept.append(wayland.QWaylandSurface(server, client, number, version))

    server.surfaceRequested.connect(make)
    self.serve(server)
    surface = self.show_()
    self.assertIn(surface, kept)
    told = []  # type: List[Any]
    listener = wayland.QWaylandDestroyListener()
    listener.fired.connect(told.append)
    resource = surface.resource()
    listener.listenForDestruction(resource)
    self.assertEqual(told, [])
    listener.fired.emit(resource)
    self.assertEqual(told, [resource])
    del told[:]
    client, = server.clients()
    client.close()
    #  What has gone is what is told of.
    self.assertEqual(told, [resource])
    self.assertEqual([*server.clients()], [])
    self.until(lambda: self.client.poll() is not None)

  def test_socket_of_the_program(self) -> None:
    """A program comes by a socket that the program has made itself; and a
    signal ends it."""
    self.serve(wayland.QWaylandCompositor())
    line = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    line.bind(os.path.join(self.folder, 'mine'))
    line.listen(1)
    self.server.addSocketDescriptor(line.detach())
    surface = self.show_(WAYLAND_DISPLAY='mine')
    one = surface.client()
    self.assertEqual(one.processId(), self.client.pid)
    one.kill(signal.SIGTERM.value)
    self.until(lambda: self.client.poll() is not None)
    self.assertEqual(self.client.returncode, -signal.SIGTERM.value)

  def test_asked_to_end(self) -> None:
    """The compositor asks a program to end, whose window then is to
    close."""
    server = wayland.QWaylandCompositor()
    self.manager = wayland.QWaylandQtWindowManager(server)
    self.serve(server)
    client, opened = self.show_().client(), []
    self.manager.sendQuitMessage(client)
    self.wait('close')
    self.manager.openUrl.connect(lambda *args: opened.append(args))
    url = QUrl('https://qt.io/needle')
    self.manager.openUrl.emit(client, url)
    self.assertEqual(opened, [(client, url)])

  def test_settings(self) -> None:
    """What a compositor is told before it begins, and its clock."""
    one, told = wayland.QWaylandCompositor(), []
    kind = type(one).ShmFormat
    one.additionalShmFormatsChanged.connect(lambda: told.append(1))
    wanted = [kind.ShmFormat_BGR888, kind.ShmFormat_RGB565]
    one.setAdditionalShmFormats(wanted)
    self.assertEqual([*one.additionalShmFormats()], wanted)
    self.assertEqual(told, [1])
    self.serve(one)
    first = one.currentTimeMsecs()
    self.until(lambda: one.currentTimeMsecs() > first)
    #  Milliseconds, and since the beginning of this one.
    self.assertLess(one.currentTimeMsecs(), 600000)
    self.assertIsNone(wayland.QWaylandSeat.fromSeatResource(None))
