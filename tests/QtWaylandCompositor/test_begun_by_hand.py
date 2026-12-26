"""
TestBegunByHand has the parts of a compositor begin one by one, as Qt tells
those it has made itself: the compositor, its seat, its screens and its
shells; and shows a window by an item that is asked by hand. By hand:
Charon opens no socket, and has nobody who connects.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from ctypes import CDLL, c_int, c_uint32, c_void_p
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QMimeData, QPointF, QRect, QSize, QSizeF
from cutienator.QtGui import QColor, QWindow

from tests.asked_through_qt import AskedThroughQt
from tests.charon_test import CharonTest
from tests.wayland_server import WaylandServer

for part in ('QtWaylandCompositor', 'QtWaylandCompositorQtShell', 'QtQuick'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtQuick import QQuickItem, QQuickWindow
from cutienator.QtWaylandCompositorQtShell import QWaylandQtShell
from cutienator import QtWaylandCompositor as wayland


class TestBegunByHand(WaylandServer, AskedThroughQt, CharonTest):
  """QWaylandCompositor, QWaylandQuickCompositor and their parts."""

  def server(self, kind: Any = wayland.QWaylandCompositor,
             name: bytes = b'charon-hand') -> Any:
    """Gives a compositor that passes for one of Qt and has not begun."""
    one = kind()
    self.takeForQts(one)
    one.setSocketName(name)
    self.assertFalse(one.isCreated())
    return one

  def hasSocket(self, name: str = 'charon-hand') -> bool:
    """Whether a program could connect."""
    return os.path.exists(os.path.join(self.folder, name))

  def test_compositor(self) -> None:
    """It has a seat and a socket once it is created, and tells of it."""
    for kind in (wayland.QWaylandCompositor,
                 wayland.QWaylandQuickCompositor):
      with self.subTest(kind=kind.__name__):
        name = 'charon-' + kind.__name__
        one, told = self.server(kind, name.encode()), []
        one.createdChanged.connect(lambda: told.append(one.isCreated()))
        self.assertFalse(self.hasSocket(name))
        self.assertIsNone(one.defaultSeat())
        one.create()
        self.assertEqual(told, [True])
        self.assertTrue(self.hasSocket(name))
        self.assertTrue(one.defaultSeat().isInitialized())

  def test_told_by_qml(self) -> None:
    """As it is told that QML begins it has a seat and no more; it is
    created as it is told that QML is done."""
    one = self.server(wayland.QWaylandQuickCompositor)
    self.assertIsNone(one.defaultSeat())
    one.classBegin()
    seat = one.defaultSeat()
    self.assertIsNotNone(seat)
    self.assertFalse(seat.isInitialized() or one.isCreated())
    self.assertFalse(self.hasSocket())
    one.componentComplete()
    self.assertTrue(one.isCreated() and self.hasSocket())
    self.assertIs(one.defaultSeat(), seat)
    self.assertTrue(seat.isInitialized())

  def test_nothing_retained(self) -> None:
    """What a program has copied Qt hands to the compositor, and does
    nothing with it itself."""
    one, data = self.server(), QMimeData()
    data.setText('needle')
    self.assertIsNone(one.retainedSelectionReceived(data))
    self.assertEqual((data.text(), [*data.formats()]),
                     ('needle', ['text/plain']))
    #  It is there for a program, which is handed the very same.
    self.assertAsked(wayland.QWaylandCompositor,
                     ('retainedSelectionReceived', (data,), None),
                     look=lambda each: each)

  def test_screens(self) -> None:
    """A screen Qt has made begins by itself. A program that asks for it is
    told so, and not let through: C++ would put it into its lists twice, and
    end the program."""
    for kind, base, window in (
        (wayland.QWaylandCompositor, wayland.QWaylandOutput, QWindow()),
        (wayland.QWaylandQuickCompositor, wayland.QWaylandQuickOutput,
         QQuickWindow())):
      with self.subTest(base=base.__name__):
        server = self.server(kind, b'charon-' + base.__name__.encode())
        server.create()
        window.resize(320, 240)
        one = base(server, window)
        self.takeForQts(one)
        with self.assertRaises(RuntimeError) as caught:
          one.initialize()
        self.assertIn('Qt made this output', str(caught.exception))
        self.assertEqual([*server.outputs()], [])
        self.until(lambda: [*server.outputs()])
        self.assertEqual([*server.outputs()], [one])
        self.assertIs(server.defaultOutput(), one)

  def test_seat(self) -> None:
    """A seat more than the one a compositor makes has the devices it is
    made for once it is told to begin, and not before the compositor
    does."""
    can = wayland.QWaylandSeat.CapabilityFlag
    for flags, wanted in (
        (can.Pointer, (True, False, False)),
        (can.Keyboard | can.Touch, (False, True, True))):
      with self.subTest(wanted=wanted):
        server = self.server(name=b'charon-%d%d%d' % wanted)
        one = wayland.QWaylandSeat(server, flags)
        self.takeForQts(one)
        one.initialize()
        self.assertFalse(one.isInitialized())
        server.create()
        self.assertFalse(one.isInitialized())
        self.assertIsNone(one.pointer() or one.keyboard() or one.touch())
        one.initialize()
        self.assertTrue(one.isInitialized())
        self.assertEqual(tuple(
            each is not None
            for each in (one.pointer(), one.keyboard(), one.touch())),
            wanted)

  def test_shells(self) -> None:
    """A shell is found in its compositor once it begins, also where it is
    told so by the class all are built on."""
    base = wayland.QWaylandCompositorExtension
    for kind, begin in (
        (wayland.QWaylandXdgShell, base.initialize),
        (wayland.QWaylandViewporter, base.initialize),
        (QWaylandQtShell, QWaylandQtShell.initialize)):
      with self.subTest(kind=kind.__name__):
        server = self.server(name=b'charon-' + kind.__name__.encode())
        server.create()
        one = kind(server)
        self.takeForQts(one)
        self.assertFalse(one.isInitialized())
        self.assertIsNone(server.extension(kind.interface()))
        begin(one)
        self.assertTrue(one.isInitialized())
        self.assertIs(server.extension(kind.interface()), one)

  def test_shell_of_a_program(self) -> None:
    """A program that has a shell of its own says what it is called for the
    programs, and has it belong to a compositor from the first."""

    class Own(wayland.QWaylandShell):
      """Goes by the description of another."""

      def extensionInterface(self) -> int:
        """Which."""
        return wayland.QWaylandXdgShell.interface()

    server = self.server()
    one = Own(server)
    self.assertIs(one.extensionContainer(), server)
    self.assertFalse(one.isInitialized())
    server.create()
    self.until(one.isInitialized)
    self.assertIn(one, [*server.extensions()])
    self.assertIs(
        server.extension(wayland.QWaylandXdgShell.interface()), one)

  def show_(self) -> Any:
    """Has a program show its window, and gives its surface."""
    self.kept = one = wayland.QWaylandQuickCompositor()
    one.setSocketName(b'charon-shown')
    self.window, self.made = QQuickWindow(), []  # type: Any, List[Any]
    self.window.resize(640, 480)
    self.output = wayland.QWaylandQuickOutput(one, self.window)
    self.shell = wayland.QWaylandXdgShell(one)
    self.shell.toplevelCreated.connect(
        lambda top, surface: self.made.append(surface))
    one.create()
    self.showOn(self.output)
    self.startProgram(one, 'xdg-shell')
    self.untilShown(
        lambda: self.made and self.made[0].surface().hasContent())
    return self.made[0].surface()

  def test_window_begun_later(self) -> None:
    """A window made of nothing is told afterwards of whom it is, and what
    libwayland knows it by."""
    surface, told = self.show_(), []
    kind = wayland.QWaylandXdgSurface
    library = CDLL('libwayland-server.so.0')
    library.wl_resource_create.argtypes = (
        c_void_p, c_void_p, c_int, c_uint32)
    library.wl_resource_create.restype = c_void_p
    #  A number of 0 has libwayland find one.
    address = library.wl_resource_create(
        surface.client().client(), kind.interface(), 1, 0)
    one = kind()
    one.shellChanged.connect(lambda: told.append('shell'))
    one.surfaceChanged.connect(lambda: told.append('surface'))
    self.assertEqual((one.shell(), one.surface()), (None, None))
    self.assertIsNone(kind.fromResource(address))
    one.initialize(self.shell, surface, wayland.QWaylandResource(address))
    self.assertEqual(told, ['shell', 'surface'])
    self.assertIs(one.shell(), self.shell)
    self.assertIs(one.surface(), surface)
    self.assertIs(kind.fromResource(address), one)
    self.assertTrue(one.isInitialized())
    #  Nobody said how much of it is the window: all of it is.
    self.assertEqual(
        one.windowGeometry(),
        QRect(0, 0, *(surface.destinationSize().width(),
                      surface.destinationSize().height())))

  def test_drawn_for_another(self) -> None:
    """The picture an item of the compositor has of a window can be asked
    for by an item of the program, and is shown there."""
    surface = self.show_()
    #  In the window it has each new picture. As one that shows nothing of
    #  its own it is not asked by Qt as well: that would take the picture
    #  away from the other one, out of sight too, and end the program.
    inner = wayland.QWaylandQuickItem(self.window.contentItem())
    self.takeForQts(inner)
    inner.setFlag(QQuickItem.Flag.ItemHasContents, False)
    inner.setOutput(self.output)
    inner.setSurface(surface)
    inner.setSize(QSizeF(120., 80.))
    asked = []  # type: List[Any]

    class Glass(QQuickItem):
      """Shows what the other one has."""

      def updatePaintNode(self, before: Any, data: Any) -> Any:
        """Asks it."""
        asked.append(before is None)
        return inner.updatePaintNode(before, data)

    one = Glass(self.window.contentItem())
    one.setFlag(QQuickItem.Flag.ItemHasContents, True)
    one.setPosition(QPointF(50., 60.))
    one.setSize(QSizeF(120., 80.))
    self.window.show()
    self.addCleanup(self.window.hide)
    picture = []  # type: List[Any]

    def shown() -> bool:
      """Whether the color of the program is there."""
      one.update()
      picture[:] = [self.window.grabWindow()]
      return picture[0].pixelColor(110, 100) == QColor(200, 40, 10)

    self.until(shown)
    self.assertTrue(asked[0])
    self.assertNotEqual(picture[0].pixelColor(40, 40), QColor(200, 40, 10))
    inner.setPaintEnabled(False)
    one.update()
    self.until(lambda: self.window.grabWindow().pixelColor(110, 100) != (
        QColor(200, 40, 10)))
