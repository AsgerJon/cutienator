"""
TestStubsByHandG29Qtwaylandcompositor tests the stubs of
QWaylandQtTextInputMethod written by hand on 2026-12-06: its constructor
and every function of it, which Qt's library has no name for, on
rituals running Qt's own code of the class, copied into the ritual file
with what moc writes for its header. They run against the real target
files, a real compositor and a real client of the Wayland server
library. Where a check stands on a ritual the target files here do not
have (one written by hand on 2026-12-06, or a part not installed here),
it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import os
import socket
import struct
import sys
import unittest
import tempfile
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List, Tuple


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


def _messages(data: bytes) -> List[Tuple[int, int]]:
  """Gives the object and the number of each event of the Wayland
  protocol in what a client received, in order."""
  out = []
  at = 0
  while at + 8 <= len(data):
    target, word = struct.unpack_from('=II', data, at)
    size = word >> 16
    if size < 8:
      break
    out.append((target, word & 0xffff))
    at += size
  return out


def _request(target: int, number: int, *words: Any) -> bytes:
  """Gives one request of a client of the Wayland protocol: each word a
  whole number (32 bits) or a str (a string of the protocol)."""
  body = b''
  for word in words:
    if isinstance(word, str):
      text = word.encode() + b'\0'
      body += struct.pack('=I', len(text)) + text
      body += b'\0' * ((-len(text)) % 4)
    else:
      body += struct.pack('=i', word)
  head = struct.pack('=II', target, ((8 + len(body)) << 16) | number)
  return head + body


def _received(sock: socket.socket) -> bytes:
  """Gives all a client has received so far, waiting for nothing."""
  sock.setblocking(False)
  data = b''
  try:
    while True:
      more = sock.recv(65536)
      if not more:
        break
      data += more
  except BlockingIOError:
    pass
  sock.setblocking(True)
  return data


class TestStubsByHandG29Qtwaylandcompositor(BaseTest):
  """The stubs of the group g29-qtwaylandcompositor, written by hand."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants; the time Qt waits for a
    client that never answers, read once by Qt's code; and the folder
    of the socket of the compositor."""
    os.environ.setdefault('QT_WAYLAND_QTTEXTINPUTMETHOD_TIMEOUT', '50')
    if not os.environ.get('XDG_RUNTIME_DIR'):
      os.environ['XDG_RUNTIME_DIR'] = tempfile.mkdtemp()
    cls.app = _app()
    from cutienator.QtGui import QGuiApplication
    if not isinstance(cls.app, QGuiApplication):
      raise unittest.SkipTest(
          'these tests need a QGuiApplication, and another '
          'application was made before them in this run')

  def _orSkip(self, call: Callable) -> Any:
    """Gives what 'call' gives, or skips the test where it stands on a
    ritual the target files here do not have yet."""
    try:
      return call()
    except NotImplementedError as missing:
      self.skipTest('needs the target files of the next four horsemen '
                    'run: %s' % str(missing)[:120])

  def _method(self) -> Any:
    """Gives a new QWaylandQtTextInputMethod in a new compositor, with
    the compositor, or skips."""
    from cutienator.QtWaylandCompositor import (QWaylandCompositor,
                                                QWaylandQtTextInputMethod)
    compositor = self._orSkip(QWaylandCompositor)
    method = self._orSkip(
        lambda: QWaylandQtTextInputMethod(compositor, compositor))
    return method, compositor

  def test_interface(self) -> None:
    """The static functions: the name and the description of the
    interface of the protocol."""
    from cutienator.QtCore import QByteArray
    from cutienator.QtWaylandCompositor import QWaylandQtTextInputMethod
    name = self._orSkip(QWaylandQtTextInputMethod.interfaceName)
    self.assertIsInstance(name, QByteArray)
    self.assertEqual(name.toStdString(), b'qt_text_input_method_v1')
    address = QWaylandQtTextInputMethod.interface()
    self.assertIsInstance(address, int)
    self.assertTrue(address)

  def test_made_from_python(self) -> None:
    """The constructor makes the object at once, with the meta-object of
    the class; what Qt answers before any client spoke."""
    from cutienator.QtCore import QVariant, Qt
    method, _ = self._method()
    self.assertEqual(method.metaObject().className(),
                     'QWaylandQtTextInputMethod')
    self.assertIsNone(method.focusedSurface())
    self.assertFalse(method.isSurfaceEnabled(None))
    Query = Qt.InputMethodQuery
    position = method.inputMethodQuery(Query.ImCursorPosition, QVariant())
    self.assertEqual(position.value(), 0)
    text = method.inputMethodQuery(Query.ImSurroundingText, QVariant())
    self.assertEqual(text.value(), '')
    after = method.inputMethodQuery(Query.ImTextAfterCursor, QVariant(3))
    self.assertEqual(after.value(), '')
    self.assertEqual(
        method.inputMethodQuery(Query.ImHints, QVariant()).value(), 0)
    unknown = method.inputMethodQuery(Query.ImEnterKeyType, QVariant())
    self.assertFalse(unknown.isValid())
    #  None in the place of either object, as C++ takes it.
    from cutienator.QtWaylandCompositor import QWaylandQtTextInputMethod
    alone = QWaylandQtTextInputMethod(None, None)
    self.assertIsNone(alone.focusedSurface())

  def test_focus_without_client(self) -> None:
    """A surface of no client takes the focus and loses it again; the
    slots and the senders do nothing with no client in focus."""
    from cutienator.QtCore import QEvent, Qt
    from cutienator.QtGui import QInputMethodEvent, QKeyEvent
    from cutienator.QtWaylandCompositor import QWaylandSurface
    method, _ = self._method()
    surface = QWaylandSurface()
    method.setFocus(surface)
    self.assertIs(method.focusedSurface(), surface)
    self.assertFalse(method.isSurfaceEnabled(surface))
    method.focusSurfaceDestroyed()
    self.assertIsNone(method.focusedSurface())
    method.setFocus(surface)
    method.setFocus(None)
    self.assertIsNone(method.focusedSurface())
    method.sendVisibleChanged()
    method.sendLocaleChanged()
    method.sendInputDirectionChanged()
    method.sendKeyboardRectangleChanged()
    key = QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_A.value,
                    Qt.KeyboardModifier.NoModifier)
    method.sendKeyEvent(key)
    method.sendInputMethodEvent(QInputMethodEvent())
    self.assertEqual(key.key(), Qt.Key.Key_A.value)

  def test_refusals(self) -> None:
    """What C++ refuses, or what would end the program, is refused in
    Python before it reaches C++."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtWaylandCompositor import (QWaylandCompositor,
                                                QWaylandQtTextInputMethod)
    with self.assertRaises(TypeError):
      QWaylandQtTextInputMethod(7, None)
    with self.assertRaises(TypeError):
      QWaylandQtTextInputMethod(None, 'compositor')
    method, compositor = self._method()
    with self.assertRaises(TypeError):
      method.add(None, 2, 1)
    with self.assertRaises(ValueError):
      method.add(0, 2, 1)
    with self.assertRaises(OverflowError):
      method.add(-1, 2, 1)
    with self.assertRaises(OverflowError):
      method.add(1, 2 ** 32, 1)
    with self.assertRaises(OverflowError):
      method.add(1, -1, 1)
    with self.assertRaises(OverflowError):
      method.add(1, 2, 2 ** 31)
    with self.assertRaises(TypeError):
      method.add(1, 2.0, 1)
    with self.assertRaises(TypeError):
      method.add(True, 2, 1)
    with self.assertRaises(TypeError):
      method.add(1, True, 1)
    with self.assertRaises(TypeError):
      method.add(1, 2, False)
    with self.assertRaises(TypeError):
      method.inputMethodQuery(0, QVariant())
    with self.assertRaises(TypeError):
      method.inputMethodQuery(Qt.InputMethodQuery.ImHints, 3)
    with self.assertRaises(TypeError):
      method.isSurfaceEnabled(compositor)
    with self.assertRaises(TypeError):
      method.setFocus(compositor)
    with self.assertRaises(TypeError):
      method.sendKeyEvent(None)
    with self.assertRaises(TypeError):
      method.sendInputMethodEvent(None)

  def test_a_real_client(self) -> None:
    """A real client of the Wayland server library binds the protocol by
    'add'; a surface of it takes the focus, and every sender reaches the
    client, as the events it receives show."""
    from cutienator.QtCore import QEvent, Qt
    from cutienator.QtGui import QInputMethodEvent, QKeyEvent
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandSurface)
    method, compositor = self._method()
    compositor.create()
    self.assertTrue(compositor.isCreated())
    try:
      server = ctypes.CDLL('libwayland-server.so.0')
    except OSError as missing:
      self.skipTest('no Wayland server library: %s' % missing)
    server.wl_client_create.restype = ctypes.c_void_p
    server.wl_client_create.argtypes = [ctypes.c_void_p, ctypes.c_int]
    ours, theirs = socket.socketpair()
    self.addCleanup(theirs.close)
    client = server.wl_client_create(compositor.display(), ours.detach())
    self.assertTrue(client)
    #  Object 1 of a client is its display: the next free id is 2.
    method.add(client, 2, 1)
    owner = QWaylandClient.fromWlClient(compositor, client)
    surface = QWaylandSurface(compositor, owner, 3, 1)
    method.setFocus(surface)
    self.assertIs(method.focusedSurface(), surface)
    self.assertFalse(method.isSurfaceEnabled(surface))
    method.sendVisibleChanged()
    method.sendKeyboardRectangleChanged()
    method.sendLocaleChanged()
    method.sendInputDirectionChanged()
    method.sendKeyEvent(QKeyEvent(QEvent.Type.KeyPress, Qt.Key.Key_A.value,
                                  Qt.KeyboardModifier.NoModifier, 'a'))
    #  Waits for the client's answer, which never comes, as long as
    #  QT_WAYLAND_QTTEXTINPUTMETHOD_TIMEOUT says.
    method.sendInputMethodEvent(QInputMethodEvent('pre', []))
    method.setFocus(None)
    compositor.processWaylandEvents()
    theirs.setblocking(False)
    data = b''
    try:
      while True:
        more = theirs.recv(65536)
        if not more:
          break
        data += more
    except BlockingIOError:
      pass
    events = [number for target, number in _messages(data) if target == 2]
    #  enter, input direction, locale, input direction (setFocus); visible,
    #  keyboard rectangle, locale, input direction; key; start and end of
    #  the input method event; leave.
    self.assertEqual(events, [0, 9, 8, 9, 6, 7, 8, 9, 2, 3, 5, 1])

  def test_made_by_qt(self) -> None:
    """An object Qt's QWaylandQtTextInputMethodManager made for a real
    client: what the client tells reaches 'isSurfaceEnabled' and
    'inputMethodQuery', and 'sendInputMethodEvent' ends as soon as the
    client acknowledges."""
    import gc
    import time
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent
    from cutienator.QtWaylandCompositor import (
        QWaylandClient, QWaylandCompositor, QWaylandQtTextInputMethod,
        QWaylandQtTextInputMethodManager, QWaylandSurface)
    name = self._orSkip(QWaylandQtTextInputMethod.interfaceName)
    from cutienator.QtCore import QByteArray
    compositor = QWaylandCompositor()
    #  A socket of its own: another test's compositor may hold the first.
    compositor.setSocketName(QByteArray(b'cutienator-g29-made-by-qt'))
    manager = QWaylandQtTextInputMethodManager(compositor)
    self.assertIsNotNone(manager.uglySide)
    compositor.create()
    for _ in range(3):
      self.app.processEvents()
    try:
      server = ctypes.CDLL('libwayland-server.so.0')
    except OSError as missing:
      self.skipTest('no Wayland server library: %s' % missing)
    server.wl_client_create.restype = ctypes.c_void_p
    server.wl_client_create.argtypes = [ctypes.c_void_p, ctypes.c_int]
    ours, theirs = socket.socketpair()
    self.addCleanup(theirs.close)
    client = server.wl_client_create(compositor.display(), ours.detach())
    #  The registry (2), the globals it names, the seat (3), the manager
    #  (4) and the text input method (5) the manager makes for the seat.
    theirs.sendall(_request(1, 1, 2))
    compositor.processWaylandEvents()
    data = _received(theirs)
    names = {}
    at = 0
    while at + 8 <= len(data):
      target, word = struct.unpack_from('=II', data, at)
      if target == 2 and word & 0xffff == 0:
        number, size = struct.unpack_from('=II', data, at + 8)
        names[data[at + 16:at + 15 + size].decode()] = number
      at += word >> 16
    manager_name = 'qt_text_input_method_manager_v1'
    theirs.sendall(_request(2, 0, names['wl_seat'], 'wl_seat', 1, 3))
    theirs.sendall(_request(2, 0, names[manager_name], manager_name, 1, 4))
    theirs.sendall(_request(4, 1, 5, 3))
    compositor.processWaylandEvents()
    self.app.processEvents()
    _received(theirs)
    found = compositor.defaultSeat().extension(name)
    address = found.uglySide.getAddress()
    del found
    gc.collect()
    method = QWaylandQtTextInputMethod._cuteAt(address)
    self.assertIsInstance(method, QWaylandQtTextInputMethod)
    self.assertEqual(method.metaObject().className(),
                     'QWaylandQtTextInputMethod')
    owner = QWaylandClient.fromWlClient(compositor, client)
    surface = QWaylandSurface(compositor, owner, 6, 1)
    method.setFocus(surface)
    self.assertIs(method.focusedSurface(), surface)
    self.assertFalse(method.isSurfaceEnabled(surface))
    #  enable; start_update, surrounding text, cursor, anchor, hints,
    #  language, end_update.
    theirs.sendall(_request(5, 1, 6))
    theirs.sendall(_request(5, 13, 1))
    theirs.sendall(_request(5, 9, 'hello world', 0))
    theirs.sendall(_request(5, 8, 5))
    theirs.sendall(_request(5, 10, 2))
    theirs.sendall(_request(5, 6, 7))
    theirs.sendall(_request(5, 12, 'da-DK'))
    theirs.sendall(_request(5, 14))
    compositor.processWaylandEvents()
    self.assertTrue(method.isSurfaceEnabled(surface))
    Query = Qt.InputMethodQuery

    def asked(query: Any, argument: Any = None) -> Any:
      """What the method answers, as a Python value."""
      answer = method.inputMethodQuery(query, QVariant(argument)
                                       if argument is not None
                                       else QVariant())
      return answer.value()

    self.assertEqual(asked(Query.ImSurroundingText), 'hello world')
    self.assertEqual(asked(Query.ImCursorPosition), 5)
    self.assertEqual(asked(Query.ImAnchorPosition), 2)
    self.assertEqual(asked(Query.ImCurrentSelection), 'llo')
    self.assertEqual(asked(Query.ImTextBeforeCursor, 2), 'lo')
    self.assertEqual(asked(Query.ImTextAfterCursor, 3), ' wo')
    self.assertEqual(asked(Query.ImHints), 7)
    self.assertEqual(asked(Query.ImPreferredLanguage), 'da-DK')
    self.assertFalse(
        method.inputMethodQuery(Query.ImQueryAll, QVariant()).isValid())
    #  The acknowledgement waits in the socket: Qt reads it while it
    #  waits, so the call ends long before the time Qt waits at most.
    theirs.sendall(_request(5, 17))
    start = time.monotonic()
    method.sendInputMethodEvent(QInputMethodEvent('pre', []))
    self.assertLess(time.monotonic() - start, 0.04)
    method.setFocus(None)
    self.assertIsNone(method.focusedSurface())
