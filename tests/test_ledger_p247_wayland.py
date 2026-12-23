"""
Ledger P247: plain arguments that ended the program, those of
QtWaylandCompositor and QtTaskTree, and the copy of a message of QtProtobuf.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import ctypes
import ctypes.util
import gc
import os
import socket
import subprocess
import sys
import tempfile
from typing import Any
from unittest import TestCase

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QByteArray, QLibraryInfo  # NOQA
from cutienator.QtCore import QMetaType  # NOQA
from cutienator.QtCore import QPointF, QSize, Qt, QVariant  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.occult import Rituals  # NOQA

START = """
import gc
from cutienator.QtWidgets import QApplication
from cutienator import QtWaylandCompositor as wayland
app = QApplication([])
"""

ONCE = START + """
class Output(wayland.QWaylandOutput):
  calls = 0

  def initialize(self) -> None:
    self.calls += 1
    super().initialize()

compositor = wayland.QWaylandCompositor()
first = Output(compositor, None)
compositor.setDefaultOutput(first)
try:
  first.initialize()
except RuntimeError as error:
  print('early', 'not created' in str(error))
compositor.create()
app.processEvents()
print('once', first.calls, len(compositor.outputs()))
second = wayland.QWaylandOutput(compositor, None)
second.initialize()
second.initialize()
app.processEvents()
print('two', len(compositor.outputs()))
for again in (compositor.create,):
  try:
    again()
  except RuntimeError:
    print('created')
compositor.processWaylandEvents()
del first, second
gc.collect()
app.processEvents()
del compositor, again
gc.collect()
print('over')
"""

QUICK = START + """
from cutienator.QtGui import QWindow
from cutienator.QtQuick import QQuickWindow
compositor = wayland.QWaylandQuickCompositor()
window = QQuickWindow()
output = wayland.QWaylandQuickOutput(compositor, window)
output.update()
compositor.create()
compositor.componentComplete()
window.show()
app.processEvents()
print('outputs', len(compositor.outputs()))
output.update()
app.processEvents()
plain = QWindow()
other = wayland.QWaylandQuickOutput(compositor, plain)
other.update()
app.processEvents()
other.update()
print('outputs', len(compositor.outputs()))
items = [wayland.QWaylandQuickItem() for _ in range(3)]
for item in items:
  item.setParentItem(window.contentItem())
items[0].raise_()
print([items.index(i) for i in window.contentItem().childItems()])
items[0].lower()
print([items.index(i) for i in window.contentItem().childItems()])
print('over')
"""

EXTENSION = START + """
class Extension(wayland.QWaylandCompositorExtension):
  def extensionInterface(self) -> None:
    return None

class Shell(wayland.QWaylandShell):
  def extensionInterface(self) -> None:
    return None

class Surface(wayland.QWaylandShellSurface):
  def extensionInterface(self) -> None:
    return None

  def createIntegration(self, item: object) -> None:
    return None

compositor = wayland.QWaylandCompositor()
other = wayland.QWaylandCompositor()
one = Extension(compositor)
app.processEvents()
print(one.isInitialized(), len(compositor.extensions()))
print(compositor.extension(b'no such') is None)
try:
  one.setExtensionContainer(other)
except RuntimeError:
  print('stays')
one.setExtensionContainer(compositor)
two = Extension()
two.initialize()
print(two.isInitialized())
two.setExtensionContainer(compositor)
two.initialize()
print(two.isInitialized(), len(compositor.extensions()))
lone = Extension(None)
app.processEvents()
print(lone.isInitialized())
shell = Shell()
print(shell.focusPolicy() == shell.FocusPolicy.AutomaticFocus)
shell.setFocusPolicy(shell.FocusPolicy.ManualFocus)
app.processEvents()
print(shell.focusPolicy() == shell.FocusPolicy.ManualFocus,
      shell.isInitialized())
surfaces = [Surface(None), Surface(compositor)]
app.processEvents()
print([each.isInitialized() for each in surfaces])
surfaces[0].initialize()
del one, two, lone, shell, surfaces, compositor, other
gc.collect()
print('over')
"""


GONE = START + """
from cutienator.QtCore import QCoreApplication, QEvent

def remove(one) -> None:
  one.deleteLater()
  QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

for way in range(5):
  compositor = wayland.QWaylandCompositor()
  if way == 0:
    output = wayland.QWaylandOutput()
    output.setCompositor(compositor)
  elif way == 2:
    output = wayland.QWaylandQuickOutput(compositor, None)
  else:
    output = wayland.QWaylandOutput(compositor, None)
  if way == 3:
    compositor.setDefaultOutput(output)
  if way == 4:
    compositor.create()
    app.processEvents()
  remove(compositor)
  try:
    output.compositor()
  except RuntimeError:
    print('gone')
  del output
  gc.collect()
print('over')
"""


class TestWaylandAndTasks(TestCase):
  """What each says now, or does."""

  @classmethod
  def setUpClass(cls) -> None:
    """There is one application."""
    cls.app = QApplication.instance() or QApplication([])

  def _part(self, name: str) -> Any:
    """A part of Qt; the test is over where it is not here."""
    if name not in Rituals.getInstalledParts():
      self.skipTest('%s is not here' % name)
    return __import__('cutienator.%s' % name, fromlist=['x'])

  def _apart(self, code: str) -> str:
    """Runs a program of its own, which has a folder for its sockets of its
    own too, and gives what it wrote."""
    self._part('QtWaylandCompositor')
    with tempfile.TemporaryDirectory() as room:
      env = dict(os.environ, XDG_RUNTIME_DIR=room,
                 PYTHONPATH=os.pathsep.join(filter(None, sys.path)))
      env.pop('WAYLAND_DISPLAY', None)
      ran = subprocess.run(
          [sys.executable, '-B', '-c', code], stdout=subprocess.PIPE,
          stderr=subprocess.PIPE, universal_newlines=True, env=env,
          cwd=room, timeout=120)
    self.assertEqual(ran.returncode, 0, ran.stderr[-2000:])
    return ran.stdout

  def test_an_output_is_initialized_once(self) -> None:
    """By the program or by its compositor, whichever comes first."""
    self.assertEqual(self._apart(ONCE).split('\n'), [
        'early True', 'once 2 1', 'two 2', 'created', 'over', ''])

  def test_an_output_goes_with_its_compositor(self) -> None:
    """One that is not initialized as well."""
    self.assertEqual(self._apart(GONE).split(), ['gone'] * 5 + ['over'])

  def test_quick(self) -> None:
    """An output whose window is none of Qt Quick, and the order of the
    items in a window."""
    self.assertEqual(self._apart(QUICK).split('\n'), [
        'outputs 1', 'outputs 2', '[1, 2, 0]', '[0, 1, 2]', 'over', ''])

  def test_an_extension_that_names_no_interface(self) -> None:
    """It is initialized, or not, and nothing is read that is not there."""
    self.assertEqual(self._apart(EXTENSION).split('\n'), [
        'True 1', 'True', 'stays', 'False', 'True 2', 'False', 'True',
        'True False', '[False, True]', 'over', ''])

  def test_with_nothing_around_it(self) -> None:
    """Outputs, surfaces and items that no compositor knows."""
    wayland = self._part('QtWaylandCompositor')
    output, surface = wayland.QWaylandOutput(), wayland.QWaylandSurface()
    with self.assertRaises(RuntimeError):
      output.initialize()
    with self.assertRaises(RuntimeError):
      wayland.QWaylandQuickOutput().initialize()
    with self.assertRaises(TypeError):
      output.setCompositor(None)
    output.frameStarted()
    self.assertIsNone(output.sendFrameCallbacks())
    self.assertIsNone(output.surfaceEnter(surface))
    self.assertIsNone(output.surfaceEnter(None))
    self.assertIsNone(wayland.QWaylandQuickOutput().update())
    self.assertFalse(surface.isInitialized())
    self.assertIsNone(surface.resource())
    for call in (surface.destroy, surface.sendFrameCallbacks,
                 surface.updateSelection):
      with self.subTest(call=call.__name__):
        with self.assertRaises(RuntimeError):
          call()
    item = wayland.QWaylandQuickItem()
    self.assertIsNone(item.raise_())
    self.assertIsNone(item.lower())
    self.assertIsNone(item.sendMouseMoveEvent(QPointF(1.0, 1.0)))
    with self.assertRaises(TypeError):
      wayland.QWaylandDrag(None)

  def test_a_compositor_not_created(self) -> None:
    """It has no events, and a buffer of nothing cannot be grabbed."""
    wayland = self._part('QtWaylandCompositor')
    for kind in (wayland.QWaylandCompositor,
                 wayland.QWaylandQuickCompositor):
      with self.subTest(kind=kind.__name__):
        compositor, said = kind(), []
        with self.assertRaises(RuntimeError):
          compositor.processWaylandEvents()
        with self.assertRaises(TypeError):
          compositor.grabSurface(None, wayland.QWaylandBufferRef())
        surface = wayland.QWaylandSurface()
        grabber = wayland.QWaylandSurfaceGrabber(surface)
        grabber.failed.connect(said.append)
        compositor.grabSurface(grabber, wayland.QWaylandBufferRef())
        grabber.grab()
        self.assertEqual(said, [grabber.Error.NoBufferAttached] * 2)
        drag = wayland.QWaylandDrag(wayland.QWaylandSeat(compositor))
        self.assertFalse(drag.visible())
        self.assertIsNone(drag.icon())
        self.assertIsNone(drag.drop())

  def test_a_seat_with_no_devices(self) -> None:
    """It gets them when its compositor is created."""
    wayland = self._part('QtWaylandCompositor')
    seat = wayland.QWaylandSeat(wayland.QWaylandCompositor())
    button, at = Qt.MouseButton.LeftButton, QPointF(1.0, 1.0)
    calls = [
        (seat.sendMousePressEvent, button),
        (seat.sendMouseReleaseEvent, button),
        (seat.sendMouseMoveEvent, None, at, at),
        (seat.sendMouseWheelEvent, Qt.Orientation.Vertical, 1),
        (seat.sendKeyPressEvent, 30),
        (seat.sendKeyReleaseEvent, 30)]  # type: Any
    for call, *args in calls:
      with self.subTest(call=call.__name__):
        with self.assertRaises(RuntimeError):
          call(*args)
    #  Here Qt looks itself.
    surface = wayland.QWaylandSurface()
    self.assertIsNone(seat.sendKeyEvent(65, True))
    self.assertEqual(seat.sendTouchPointPressed(surface, 0, at), 0)

  def test_an_item_with_no_shell_surface(self) -> None:
    """Qt takes the shell surface from the item."""
    wayland = self._part('QtWaylandCompositor')
    for kind in (wayland.QWaylandIviSurface,
                 wayland.QWaylandWlShellSurface):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(ValueError):
          kind().createIntegration(wayland.QWaylandQuickShellSurfaceItem())
    with self.assertRaises(RuntimeError):
      wayland.QWaylandWlShellSurface().ping()

  def test_a_surface_has_one_role(self) -> None:
    """A second one is told to the client; there is none here."""
    wayland = self._part('QtWaylandCompositor')
    surface = wayland.QWaylandSurface()
    one = wayland.QWaylandSurfaceRole(QByteArray(b'one'))
    two = wayland.QWaylandSurfaceRole(QByteArray(b'two'))
    self.assertTrue(surface.setRole(None, None, 0))
    self.assertTrue(surface.setRole(one, None, 0))
    self.assertTrue(surface.setRole(one, None, 0))
    for other in (two, None):
      with self.assertRaises(ValueError):
        surface.setRole(other, None, 0)
    room = ctypes.create_string_buffer(64)
    with self.assertRaises(RuntimeError):
      surface.setRole(two, ctypes.addressof(room), 0)
    self.assertEqual(surface.role().name(), QByteArray(b'one'))

  def test_a_tree_with_no_recipe(self) -> None:
    """Qt waits for its end for ever."""
    tasks, did = self._part('QtTaskTree'), []
    tree = tasks.QTaskTree()
    with self.assertRaises(RuntimeError):
      tree.runBlocking()
    tree.setRecipe(tasks.Group([tasks.QSyncTask(lambda: did.append(1))]))
    self.assertEqual(tree.runBlocking(), tasks.DoneWith.Success)
    self.assertEqual(tree.runBlocking(), tasks.DoneWith.Success)
    self.assertEqual(did, [1, 1])
    empty = tasks.QTaskTree(tasks.Group([]))
    self.assertEqual(empty.runBlocking(), tasks.DoneWith.Success)

  def test_an_adapter_with_no_task(self) -> None:
    """Each starts the task it is given, and tells the interface."""
    tasks = self._part('QtTaskTree')
    interface, tree = tasks.QTaskInterface(), tasks.QTaskTree()
    for kind in (tasks.QProcessTaskAdapter, tasks.QTaskTreeTaskAdapter,
                 tasks.QTimeoutTaskAdapter):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(TypeError):
          kind()(None, interface)
        with self.assertRaises(TypeError):
          kind()(None, None)
    with self.assertRaises(ValueError):
      tasks.QTimeoutTaskAdapter()(0, interface)
    tree.setRecipe(tasks.Group([]))
    self.assertIsNone(tasks.QTaskTreeTaskAdapter()(tree, interface))
    self.assertFalse(tree.isRunning())
    time = ctypes.c_int64(1)
    adapter = tasks.QTimeoutTaskAdapter()
    self.assertIsNone(adapter(ctypes.addressof(time), interface))
    del adapter

  def test_a_message_with_no_function(self) -> None:
    """It has a description of its fields, and nothing that reads them."""
    protobuf = self._part('QtProtobuf')
    number = QMetaType(QMetaType.Type.Int)
    entry = protobuf.QProtobufMapEntryBase(number, number, None)
    self.assertFalse(entry.property('key').isValid())
    self.assertFalse(entry.setProperty('key', QVariant(1)))
    for kind in (protobuf.QProtobufSerializer,
                 protobuf.QProtobufJsonSerializer):
      with self.subTest(kind=kind.__name__):
        with self.assertRaises(RuntimeError):
          entry.serialize(kind())
        with self.assertRaises(RuntimeError):
          kind().serialize(entry)
    with self.assertRaises(RuntimeError):
      protobuf.QProtobufMessage(entry)

  def test_the_copy_of_a_message(self) -> None:
    """It is a message of the same class, with a place for its fields."""
    protobuf = self._part('QtProtobuf')
    folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.LibrariesPath)
    try:
      ctypes.CDLL(os.path.join(
          str(folder), 'libQt6ProtobufWellKnownTypes.so.6'))
    except OSError:
      self.skipTest('the messages that Qt ships are not here')
    make = protobuf.QProtobufMessage.constructByName
    message = make('google.protobuf.Timestamp')
    if message is None:
      self.skipTest('the messages that Qt ships are not here')
    message.setProperty('seconds', QVariant(77))
    json = protobuf.QProtobufJsonSerializer()
    text = QByteArray(b'{"seconds":77}')
    for other in (copy.copy(message), copy.deepcopy(message),
                  protobuf.QProtobufMessage(message)):
      self.assertEqual(json.serialize(other), text)
      message.setProperty('seconds', QVariant(5))
      self.assertEqual(json.serialize(other), text)
      message.setProperty('seconds', QVariant(77))
    with self.assertRaises(TypeError):
      message.swap(make('google.protobuf.Any'))
    message.swap(make('google.protobuf.Timestamp'))
    del message, other
    gc.collect()

  def _created(self) -> Any:
    """A compositor that is created, with a socket in a folder of its
    own."""
    wayland = self._part('QtWaylandCompositor')
    names = ('XDG_RUNTIME_DIR', 'WAYLAND_DISPLAY')
    held = {name: os.environ.pop(name, None) for name in names}
    room = tempfile.TemporaryDirectory()
    self.addCleanup(room.cleanup)
    os.environ['XDG_RUNTIME_DIR'] = room.name
    try:
      compositor = wayland.QWaylandCompositor()
      compositor.create()
    finally:
      for name, value in held.items():
        os.environ.pop(name, None)
        if value is not None:
          os.environ[name] = value
    return compositor

  def _client(self, compositor: Any) -> Any:
    """A Wayland client of a compositor, and its 'wl_client'."""
    wayland = self._part('QtWaylandCompositor')
    path = ctypes.util.find_library('wayland-server')
    if path is None:
      self.skipTest('needs the Wayland server library')
    server = ctypes.CDLL(path)
    server.wl_client_create.restype = ctypes.c_void_p
    server.wl_client_create.argtypes = [ctypes.c_void_p, ctypes.c_int]
    ours, theirs = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    self.addCleanup(ours.close)
    self.addCleanup(theirs.close)
    raw = server.wl_client_create(
        compositor.display(), os.dup(ours.fileno()))
    return wayland.QWaylandClient.fromWlClient(compositor, raw), raw

  def test_a_surface_of_a_client(self) -> None:
    """What a compositor does with one goes on as before."""
    wayland = self._part('QtWaylandCompositor')
    compositor = self._created()
    client, _ = self._client(compositor)
    surface = wayland.QWaylandSurface(compositor, client, 2, 4)
    self.assertTrue(surface.isInitialized())
    self.assertTrue(surface.resource())
    self.assertIsNotNone(surface.inputMethodControl())
    with self.assertRaises(RuntimeError):
      surface.initialize(compositor, client, 3, 4)
    output = wayland.QWaylandOutput(compositor, None)
    output.initialize()
    output.surfaceEnter(surface)
    surface.sendFrameCallbacks()
    surface.updateSelection()
    item = wayland.QWaylandQuickItem()
    item.setSurface(surface)
    self.assertIs(item.surface(), surface)
    item.sendMouseMoveEvent(QPointF(1.0, 1.0))
    one = wayland.QWaylandSurfaceRole(QByteArray(b'one'))
    two = wayland.QWaylandSurfaceRole(QByteArray(b'two'))
    self.assertTrue(surface.setRole(one, None, 0))
    self.assertFalse(surface.setRole(two, surface.resource(), 0))
    item.setSurface(None)
    surface.destroy()
    del item, output, client, compositor
    gc.collect()

  def test_a_number_the_client_cannot_have(self) -> None:
    """One out of turn, and one it names an object by already."""
    wayland = self._part('QtWaylandCompositor')
    compositor = self._created()
    seat = compositor.defaultSeat()
    third = wayland.QWaylandTextInputV3(compositor, compositor)
    method = wayland.QWaylandQtTextInputMethod(compositor, compositor)
    late = wayland.QWaylandSurface()
    calls = [
        lambda c, w, n: wayland.QWaylandSurface(compositor, c, n, 4),
        lambda c, w, n: wayland.QWaylandQuickSurface(compositor, c, n, 4),
        lambda c, w, n: late.initialize(compositor, c, n, 4),
        lambda c, w, n: third.add(w, n, 1),
        lambda c, w, n: method.add(w, n, 1),
        lambda c, w, n: seat.keyboard().addClient(c, n, 5),
        lambda c, w, n: seat.pointer().addClient(c, n, 5),
        lambda c, w, n: seat.touch().addClient(c, n, 5)]
    kept = []
    for place, call in enumerate(calls):
      with self.subTest(place=place):
        for number in (200, 1):
          with self.assertRaises(ValueError):
            call(*self._client(compositor), number)
        for number in (2, 0):
          if number or place != 2:
            kept.append(call(*self._client(compositor), number))
    self.assertTrue(late.isInitialized())
    self.assertTrue(kept[0].resource())
    del kept, late, seat, third, method, compositor
    gc.collect()

  def test_a_toplevel(self) -> None:
    """It needs a surface, and a resource that stands for something."""
    wayland = self._part('QtWaylandCompositor')
    compositor = self._created()
    shell = wayland.QWaylandXdgShell(compositor)
    client, raw = self._client(compositor)
    server = ctypes.CDLL(ctypes.util.find_library('wayland-server'))
    make = server.wl_resource_create
    make.restype = ctypes.c_void_p
    make.argtypes = [
        ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int, ctypes.c_uint32]

    folder = QLibraryInfo.path(QLibraryInfo.LibraryPath.LibrariesPath)
    library = ctypes.CDLL(os.path.join(
        str(folder), 'libQt6WaylandCompositor.so.6'))
    face = library._ZN15QtWaylandServer12xdg_toplevel9interfaceEv
    face.restype = ctypes.c_void_p

    def resource(interface: int) -> Any:
      return wayland.QWaylandResource(make(raw, interface, 1, 0))

    surface = wayland.QWaylandSurface(compositor, client, 2, 4)
    window = wayland.QWaylandXdgSurface(
        shell, surface, resource(wayland.QWaylandXdgSurface.interface()))
    kind = wayland.QWaylandXdgToplevel
    with self.assertRaises(RuntimeError):
      kind(window, wayland.QWaylandResource())
    with self.assertRaises(RuntimeError):
      kind(wayland.QWaylandXdgSurface(), wayland.QWaylandResource())
    with self.assertRaises(TypeError):
      kind(None, wayland.QWaylandResource())
    level = kind(window, resource(face()))
    self.assertIs(level.xdgSurface(), window)
    self.assertTrue(level.sendMaximized(QSize(30, 20)))
    self.assertIsNone(level.sendClose())
    del level, window, surface, client, shell, compositor
    gc.collect()

  def test_what_a_seat_sends(self) -> None:
    """To a surface of a client, and to one of none."""
    wayland = self._part('QtWaylandCompositor')
    compositor, at = self._created(), QPointF(1.0, 1.0)
    seat = compositor.defaultSeat()
    client, _ = self._client(compositor)
    surface = wayland.QWaylandSurface(compositor, client, 2, 4)
    seat.keyboard().addClient(client, 3, 5)
    seat.pointer().addClient(client, 4, 5)
    seat.touch().addClient(client, 5, 5)
    view, lost = wayland.QWaylandView(), wayland.QWaylandView()
    view.setSurface(surface)
    self.assertTrue(seat.setKeyboardFocus(surface))
    self.assertIs(seat.keyboardFocus(), surface)
    seat.sendKeyPressEvent(30)
    seat.keyboard().sendKeyModifiers(client, 1)
    seat.sendMouseMoveEvent(view, at, at)
    self.assertIs(seat.mouseFocus(), view)
    self.assertTrue(seat.sendTouchPointPressed(surface, 0, at))
    seat.sendTouchFrameEvent(client)
    seat.sendTouchCancelEvent(client)
    other = wayland.QWaylandSurface()
    lost.setSurface(other)
    pressed = Qt.TouchPointState.TouchPointPressed
    for call, *args in (
        (seat.setKeyboardFocus, other), (seat.keyboard().setFocus, other),
        (seat.sendMouseMoveEvent, lost, at, at),
        (seat.pointer().sendMouseMoveEvent, lost, at, at),
        (seat.sendTouchPointPressed, other, 0, at),
        (seat.touch().sendTouchPointEvent, other, 0, at,
         pressed)):  # type: Any
      with self.subTest(call=call.__name__):
        with self.assertRaises(RuntimeError):
          call(*args)
    for call, *args in (
        (seat.keyboard().addClient, None, 0, 1),
        (seat.keyboard().sendKeyModifiers, None, 0),
        (seat.pointer().addClient, None, 0, 1),
        (seat.pointer().sendButton, None, 0, Qt.MouseButton.LeftButton, 1),
        (seat.touch().addClient, None, 0, 1),
        (seat.touch().sendFrameEvent, None),
        (seat.touch().sendCancelEvent, None),
        (seat.sendTouchFrameEvent, None),
        (seat.sendTouchPointPressed, None, 0, at),
        (wayland.QWaylandPointer, None),
        (wayland.QWaylandTouch, None)):  # type: Any
      with self.subTest(call=call.__name__):
        with self.assertRaises(TypeError):
          call(*args)
    with self.assertRaises(ValueError):
      seat.pointer().sendButton(0, 0, Qt.MouseButton.LeftButton, 1)
    self.assertTrue(seat.pointer().sendButton(
        seat.pointer().focusResource(), 0, Qt.MouseButton.LeftButton, 1))
    self.assertTrue(seat.setKeyboardFocus(None))
    self.assertIsNone(seat.keyboardFocus())
    del view, lost, other, surface, client, seat, compositor
    gc.collect()
