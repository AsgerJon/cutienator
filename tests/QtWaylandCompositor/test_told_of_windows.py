"""
TestToldOfWindows has a compositor of Python hear of the window of a program
as it changes, and tell of it in the place of Qt: each signal comes once and
with its own words. By hand: a window is there only once somebody has
connected.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QPoint, QPointF, QRect, QSize, Qt
from cutienator.QtGui import QWindow

from tests.wayland_server import WaylandServer

if 'QtWaylandCompositor' not in Rituals.getInstalledParts():
  raise SkipTest('QtWaylandCompositor is not installed here')

from cutienator import QtWaylandCompositor as wayland  # noqa: E402

LEFT, STATE = Qt.MouseButton.LeftButton, wayland.QWaylandXdgToplevel.State


class TestToldOfWindows(WaylandServer):
  """QWaylandXdgToplevel, and the signals of the classes around it."""

  def setUp(self) -> None:
    """A compositor that shows the window of a program."""
    super().setUp()
    self.server = one = wayland.QWaylandCompositor()
    one.setSocketName(b'charon-told')
    self.window = QWindow()
    self.window.resize(640, 480)
    self.output = wayland.QWaylandOutput(one, self.window)
    self.shell = wayland.QWaylandXdgShell(one)
    self.made = []  # type: List[Any]
    self.shell.toplevelCreated.connect(
        lambda top, surface: self.made.append((top, surface)))
    one.create()
    self.showOn(self.output)
    self.startProgram(one, 'xdg-shell')
    self.untilShown(
        lambda: self.made and self.made[0][1].surface().hasContent())
    (self.top, self.xdg), = self.made
    self.surface, self.seat = self.xdg.surface(), one.defaultSeat()

  def view(self) -> Any:
    """Gives a view of the window."""
    one = wayland.QWaylandView()
    one.setSurface(self.surface)
    one.setOutput(self.output)
    return one

  def assertTold(self, one: Any, name: str, *words: Any) -> None:
    """Has the program emit a signal, and asserts that it comes once and
    with the words it was given."""
    with self.subTest(kind=type(one).__name__, name=name):
      told = []  # type: List[Any]
      signal = getattr(one, name)

      def hear(*found: Any) -> None:
        """Notes it."""
        told.append(found)

      signal.connect(hear)
      signal.emit(*words)
      signal.disconnect(hear)
      self.assertEqual(told, [words])

  def test_heard(self) -> None:
    """What the window is changes as the program has drawn it so, and is
    told of then."""
    top, told = self.top, []
    self.assertEqual(top.decorationMode(),
                     type(top).DecorationMode.ClientSideDecoration)
    self.assertIsNone(type(top).fromResource(None))
    #  Of all the program has here one thing is this window.
    found = [type(top).fromResource(each)
             for each in self.resources(self.surface.client())]
    self.assertEqual([each for each in found if each is not None], [top])
    self.assertGreater(len(found), 1)
    for name, ask in (
        ('statesChanged', lambda: [*top.states()]),
        ('maximizedChanged', top.maximized),
        ('fullscreenChanged', top.fullscreen),
        ('resizingChanged', top.resizing),
        ('activatedChanged', top.activated)):
      getattr(top, name).connect(
          lambda name=name, ask=ask: told.append((name, ask())))
    #  The states may be told as numbers, as Qt's older function takes them.
    #  It gives the number of what it sent, the next one of the compositor.
    before = self.server.nextSerial()
    self.assertEqual(top.sendConfigure(QSize(200, 100), [
        STATE.MaximizedState.value, STATE.ActivatedState.value]), before + 1)
    self.assertEqual(self.wait('size', 200), ['size', 200, 100])
    self.until(lambda: len(told) == 3)
    self.assertEqual(
        sorted(name for name, _ in told),
        ['activatedChanged', 'maximizedChanged', 'statesChanged'])
    self.assertIn(('statesChanged', [
        STATE.MaximizedState, STATE.ActivatedState]), told)
    self.assertIn(('maximizedChanged', True), told)
    del told[:]
    top.sendConfigure(QSize(210, 110), [STATE.FullscreenState.value])
    self.until(lambda: len(told) == 4)
    self.assertIn(('fullscreenChanged', True), told)
    self.assertIn(('maximizedChanged', False), told)

  def test_window(self) -> None:
    """What only a window would ask for, told by the program."""
    top, seat = self.top, self.seat
    for name in (
        'parentToplevelChanged', 'titleChanged', 'appIdChanged',
        'maxSizeChanged', 'minSizeChanged', 'statesChanged',
        'maximizedChanged', 'fullscreenChanged', 'resizingChanged',
        'activatedChanged', 'decorationModeChanged', 'modalChanged',
        'setMaximized', 'unsetMaximized', 'unsetFullscreen',
        'setMinimized'):
      self.assertTold(top, name)
    self.assertTold(top, 'startMove', seat)
    self.assertTold(
        top, 'startResize', seat, Qt.Edge.RightEdge | Qt.Edge.BottomEdge)
    self.assertTold(top, 'showWindowMenu', seat, QPoint(3, 4))
    self.assertTold(top, 'setFullscreen', self.output)
    #  Only told: the window is what it was.
    self.assertEqual((top.maximized(), top.fullscreen()), (False, False))

  def test_devices(self) -> None:
    """What the seat, its devices and the compositor tell."""
    seat, client = self.seat, self.surface.client()
    self.assertTold(seat.pointer(), 'outputChanged')
    self.assertTold(seat.pointer(), 'buttonPressedChanged')
    self.assertTold(seat.keyboard(), 'focusChanged', self.surface)
    self.assertTold(seat.keyboard(), 'repeatRateChanged', 33)
    self.assertTold(seat.keyboard(), 'repeatDelayChanged', 444)
    self.assertTold(
        seat, 'cursorSurfaceRequested', self.surface, 5, 6, client)
    self.assertTold(seat.drag(), 'iconChanged')
    self.assertTold(seat.drag(), 'dragStarted')
    self.assertTold(self.surface, 'dragStarted', seat.drag())
    self.assertTold(self.server, 'surfaceRequested', client, 77, 4)
    self.assertTold(self.server, 'defaultSeatChanged', seat, None)
    self.assertTold(
        self.shell, 'toplevelCreated', self.top, self.xdg)
    control = self.surface.inputMethodControl()
    asked = Qt.InputMethodQuery
    self.assertTold(control, 'enabledChanged', True)
    self.assertTold(control, 'updateInputMethod',
                    asked.ImHints | asked.ImEnabled)

  def test_pressed(self) -> None:
    """A button is told of as it goes down and as it comes up."""
    mouse, told = self.seat.pointer(), []
    mouse.buttonPressedChanged.connect(
        lambda: told.append(mouse.isButtonPressed()))
    self.seat.sendMouseMoveEvent(
        self.view(), QPointF(5., 5.), QPointF(5., 5.))
    self.seat.sendMousePressEvent(LEFT)
    self.wait('press')
    self.seat.sendMouseReleaseEvent(LEFT)
    self.wait('release')
    self.assertEqual(told, [True, False])

  def test_menu(self) -> None:
    """A menu of the program tells where it is to be."""
    come, told = [], []
    self.shell.popupCreated.connect(lambda *args: come.append(args))
    self.seat.setKeyboardFocus(self.surface)
    self.seat.sendMouseMoveEvent(
        self.view(), QPointF(5., 5.), QPointF(5., 5.))
    self.seat.sendMousePressEvent(LEFT)
    self.wait('press')
    self.seat.sendMouseReleaseEvent(LEFT)
    self.wait('release')
    self.tell('menu')
    self.until(lambda: come and come[0][1].surface().hasContent())
    popup, surface = come[0]
    popup.configuredGeometryChanged.connect(
        lambda: told.append(popup.configuredGeometry()))
    wanted = QRect(QPoint(7, 8), popup.positionerSize())
    popup.sendConfigure(wanted)
    self.until(lambda: told)
    self.assertEqual(told, [wanted])
    self.assertTold(popup, 'configuredGeometryChanged')
    self.assertTold(self.shell, 'popupCreated', popup, surface)
    popup.sendPopupDone()
    self.wait('menu gone')

  def test_not_carried_on(self) -> None:
    """What the program takes along leaves the window again, and then falls
    nowhere."""
    drag, view = self.seat.drag(), self.view()
    self.seat.setKeyboardFocus(self.surface)
    self.tell('drag needle')
    self.tell('screen')
    self.wait('screen')
    self.seat.sendMouseMoveEvent(view, QPointF(5., 5.), QPointF(5., 5.))
    self.seat.sendMousePressEvent(LEFT)
    self.until(drag.visible)
    drag.dragMove(self.surface, QPointF(20., 30.))
    self.wait('enter')
    drag.cancelDrag()
    #  It is over no window now. Where it was over one, the program would
    #  hear that its text was copied.
    drag.drop()
    self.assertEqual(self.wait('dragged'), ['dragged', 'IgnoreAction'])
    self.assertFalse(drag.visible())
