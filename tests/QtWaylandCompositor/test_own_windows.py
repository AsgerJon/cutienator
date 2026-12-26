"""
TestOwnWindows has a compositor of Python make the windows of its programs
itself, of a class of its own, in each shell that lets it; and what QML lays
into a class of the compositor. By hand: a window is there only once
somebody has connected.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QObject, QPoint, QSize

from tests.wayland_server import WaylandServer

for part in ('QtWaylandCompositorQtShell', 'QtWaylandCompositor', 'QtQuick'):
  if part not in Rituals.getInstalledParts():
    raise SkipTest('%s is not installed here' % part)

from cutienator.QtQuick import QQuickWindow  # noqa: E402
from cutienator import QtWaylandCompositor as wayland  # noqa: E402
from cutienator import QtWaylandCompositorQtShell as shells  # noqa: E402

ITEM = wayland.QWaylandQuickShellSurfaceItem
SHOWN = wayland.QWaylandQuickShellIntegration


class TestOwnWindows(WaylandServer):
  """QWaylandWlShellSurface, QWaylandIviSurface, QWaylandQtShellSurface."""

  def serve(self) -> None:
    """A compositor whose windows are items of QtQuick."""
    self.server = one = wayland.QWaylandQuickCompositor()
    one.setSocketName(b'charon-own')
    self.window = QQuickWindow()
    self.window.resize(640, 480)
    self.output = wayland.QWaylandQuickOutput(one, self.window)
    self.asked, self.made = [], []  # type: List[Any], List[Any]

  def show_(self, shell: str, **more: str) -> Any:
    """Has the program show its window, and gives that."""
    self.server.create()
    self.showOn(self.output)
    self.startProgram(self.server, shell, **more)
    self.untilShown(
        lambda: self.made and self.made[0].surface().hasContent())
    return self.made[0]

  def own(self, base: Any, *before: Any) -> Any:
    """Gives a class built on one of Qt's windows that notes how it is
    shown, and is handed what the shell asks for, by its own function or as
    it is made."""

    class Own(base):
      """Notes for which item it is asked."""

      def createIntegration(self, item: Any) -> Any:
        """Notes it, and hands it on."""
        items.append(item)
        given.append(super().createIntegration(item))
        return given[-1]

    items, given = [], []  # type: List[Any], List[Any]
    self.items, self.given = items, given
    return Own

  def assertShown(self, one: Any) -> None:
    """Asserts that an item of QtQuick shows a window of the program, and
    asks it how."""
    item = ITEM(self.window.contentItem())
    item.setOutput(self.output)
    item.setShellSurface(one)
    self.assertIs(item.shellSurface(), one)
    self.assertIs(item.surface(), one.surface())
    self.assertEqual(self.items, [item])
    self.assertIsInstance(self.given[0], SHOWN)
    item.setShellSurface(None)

  def assertGivenByQt(self, one: Any) -> None:
    """Asserts that a window Qt has made says how it is shown."""
    item = ITEM(self.window.contentItem())
    item.setOutput(self.output)
    item.setShellSurface(one)
    self.shown = one.createIntegration(item)
    self.assertIsInstance(self.shown, SHOWN)
    self.assertIsNot(self.shown, one.createIntegration(item))
    #  The class it is built on asks the window as well.
    self.assertIs(type(wayland.QWaylandShellSurface.createIntegration(
        one, item)), type(self.shown))

  def test_qt_shell(self) -> None:
    """A window of Qt's own shell, made as it is asked for."""
    self.serve()
    shell = shells.QWaylandQtShell(self.server)
    kind = self.own(shells.QWaylandQtShellSurface)
    shell.qtShellSurfaceCreated.connect(self.made.append)
    shell.qtShellSurfaceRequested.connect(
        lambda *args: self.asked.append(kind(shell, *args)))
    one = self.show_('qt-shell')
    self.assertIs(one, self.asked[0])
    self.assertEqual(one.windowTitle(), 'hay')
    self.assertShown(one)

  def test_qt_shell_begun_later(self) -> None:
    """The same, made of nothing and told afterwards what it is."""
    self.serve()
    shell = shells.QWaylandQtShell(self.server)
    kind, told = self.own(shells.QWaylandQtShellSurface), []

    def make(surface: Any, resource: Any) -> None:
      """Makes one."""
      one = kind()
      self.assertIsNone(one.surface())
      one.surfaceChanged.connect(lambda: told.append(one.surface()))
      one.initialize(shell, surface, resource)
      self.assertIs(kind.fromResource(resource.resource()), one)
      self.assertEqual(told, [surface])
      self.asked.append(one)

    shell.qtShellSurfaceCreated.connect(self.made.append)
    shell.qtShellSurfaceRequested.connect(make)
    one = self.show_('qt-shell')
    self.assertIs(one, self.asked[0])
    self.assertEqual(one.minimumSize(), QSize(60, 50))

  def test_made_by_qt(self) -> None:
    """A window that Qt made says how it is shown as well."""
    self.serve()
    shell = shells.QWaylandQtShell(self.server)
    shell.qtShellSurfaceCreated.connect(self.made.append)
    self.assertGivenByQt(self.show_('qt-shell'))

  def test_wl_shell(self) -> None:
    """The oldest shell: who is there, and whether it answers."""
    self.serve()
    shell = wayland.QWaylandWlShell(self.server)
    kind, told = self.own(wayland.QWaylandWlShellSurface), []
    shell.wlShellSurfaceCreated.connect(self.made.append)

    def make(surface: Any, resource: Any) -> None:
      """Makes one."""
      one = kind(shell, surface, resource)
      self.assertIs(kind.fromResource(resource.resource()), one)
      self.asked.append(one)

    shell.wlShellSurfaceRequested.connect(make)
    one = self.show_('wl-shell')
    self.assertIs(one, self.asked[0])
    self.assertIs(one.shell(), shell)
    client = one.surface().client()
    self.assertEqual([*shell.shellSurfacesForClient(client)], [one])
    self.assertEqual([*shell.shellSurfacesForClient(None)], [])
    one.pong.connect(lambda: told.append('pong'))
    one.ping()
    self.until(lambda: told)
    one.sendConfigure(QSize(200, 100), type(one).ResizeEdge.NoneEdge)
    self.assertEqual(self.wait('size', 200), ['size', 200, 100])
    self.assertShown(one)
    self.assertEqual(told, ['pong'])

  def test_wl_shell_begun_later(self) -> None:
    """The same, made of nothing; and what the program would ask for."""
    self.serve()
    shell = wayland.QWaylandWlShell(self.server)
    kind, told = self.own(wayland.QWaylandWlShellSurface), []

    def make(surface: Any, resource: Any) -> None:
      """Makes one."""
      one = kind()
      one.initialize(shell, surface, resource)
      self.assertIs(one.surface(), surface)
      self.asked.append(one)

    shell.wlShellSurfaceCreated.connect(self.made.append)
    shell.wlShellSurfaceRequested.connect(make)
    one = self.show_('wl-shell')
    self.assertIs(one, self.asked[0])
    seat, edge = self.server.defaultSeat(), kind.ResizeEdge
    one.startMove.connect(told.append)
    one.startResize.connect(lambda *args: told.append(args))
    one.setPopup.connect(lambda *args: told.append(args))
    one.startMove.emit(seat)
    one.startResize.emit(seat, edge.TopLeftEdge)
    one.setPopup.emit(seat, one.surface(), QPoint(3, 4))
    self.assertEqual(told, [
        seat, (seat, edge.TopLeftEdge), (seat, one.surface(), QPoint(3, 4))])

  def test_wl_shell_made_by_qt(self) -> None:
    """A window that Qt made says how it is shown as well."""
    self.serve()
    shell = wayland.QWaylandWlShell(self.server)
    shell.wlShellSurfaceCreated.connect(self.made.append)
    self.assertGivenByQt(self.show_('wl-shell'))

  def test_ivi_shell(self) -> None:
    """The shell of cars: each window has a number, that its program was
    given."""
    self.serve()
    shell = wayland.QWaylandIviApplication(self.server)
    kind = self.own(wayland.QWaylandIviSurface)
    shell.iviSurfaceCreated.connect(self.made.append)

    def make(surface: Any, number: int, resource: Any) -> None:
      """Makes one."""
      one = kind(shell, surface, number, resource)
      self.assertIs(kind.fromResource(resource.resource()), one)
      self.asked.append((number, one))

    shell.iviSurfaceRequested.connect(make)
    one = self.show_('ivi-shell', QT_IVI_SURFACE_ID='77')
    self.assertEqual(self.asked, [(77, one)])
    self.assertEqual(one.iviId(), 77)
    one.sendConfigure(QSize(210, 110))
    self.assertEqual(self.wait('size', 210), ['size', 210, 110])
    self.assertShown(one)

  def test_ivi_shell_begun_later(self) -> None:
    """The same, made of nothing."""
    self.serve()
    shell = wayland.QWaylandIviApplication(self.server)
    kind = self.own(wayland.QWaylandIviSurface)

    def make(surface: Any, number: int, resource: Any) -> None:
      """Makes one with another number."""
      one = kind()
      one.initialize(shell, surface, number + 1, resource)
      self.asked.append(one)

    shell.iviSurfaceCreated.connect(self.made.append)
    shell.iviSurfaceRequested.connect(make)
    one = self.show_('ivi-shell', QT_IVI_SURFACE_ID='77')
    self.assertIs(one, self.asked[0])
    self.assertEqual(one.iviId(), 78)

  def test_ivi_shell_made_by_qt(self) -> None:
    """A window that Qt made says how it is shown as well."""
    self.serve()
    shell = wayland.QWaylandIviApplication(self.server)
    shell.iviSurfaceCreated.connect(self.made.append)
    self.assertGivenByQt(self.show_('ivi-shell', QT_IVI_SURFACE_ID='77'))

  def test_told_by_the_program(self) -> None:
    """What the shells tell as a window is asked for, told by the
    program."""
    surface = wayland.QWaylandSurface()
    resource = wayland.QWaylandResource()
    for one, name, args in (
        (wayland.QWaylandWlShell(), 'wlShellSurfaceRequested', ()),
        (shells.QWaylandQtShell(), 'qtShellSurfaceRequested', ()),
        (wayland.QWaylandIviApplication(), 'iviSurfaceRequested', (9,))):
      with self.subTest(name=name):
        told = []  # type: List[Any]
        getattr(one, name).connect(lambda *found: told.append(found))
        getattr(one, name).emit(surface, *args, resource)
        self.assertEqual(told[0][:-1], (surface, *args))
        self.assertEqual(told[0][-1].resource(), resource.resource())
    one, told = shells.QWaylandQtShell(), []
    made = shells.QWaylandQtShellSurface()
    one.qtShellSurfaceCreated.connect(told.append)
    one.qtShellSurfaceCreated.emit(made)
    self.assertEqual(told, [made])

  def test_laid_into(self) -> None:
    """What QML writes inside of one of these lies in a list, that Qt asks
    by four functions."""
    for kind in (
        shells.QWaylandQtShellSurface, wayland.QWaylandWlShellSurface,
        wayland.QWaylandIviSurface, wayland.QWaylandXdgSurface,
        wayland.QWaylandQuickOutput, wayland.QWaylandQuickSurface,
        wayland.QWaylandXdgOutputV1, wayland.QWaylandKeymap):
      with self.subTest(kind=kind.__name__):
        one, other = kind(), kind()
        first, second = QObject(), QObject()
        whole, else_ = one.data(), other.data()
        at, elsewhere = (
            each.uglySide.getAddress() for each in (whole, else_))
        self.assertEqual(kind.countFunction(at), 0)
        kind.appendFunction(at, first)
        kind.appendFunction(at, second)
        self.assertEqual(kind.countFunction(at), 2)
        self.assertEqual(kind.countFunction(elsewhere), 0)
        self.assertIs(kind.atFunction(at, 0), first)
        self.assertIs(kind.atFunction(at, 1), second)
        self.assertEqual([*one.data()], [first, second])
        kind.clearFunction(at)
        self.assertEqual(kind.countFunction(at), 0)
        self.assertEqual([*one.data()], [])
