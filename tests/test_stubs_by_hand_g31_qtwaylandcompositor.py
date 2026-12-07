"""
TestStubsByHandG31QtWaylandCompositor tests the functions of
QWaylandTextInputV3 written by hand on 2026-12-06 in place of their stubs:
the constructor, 'add', 'focus', 'focusSurfaceDestroyed',
'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
'sendInputMethodEvent', 'sendKeyEvent' and 'setFocus'. Qt's library keeps
the whole class to itself; their rituals stand on Qt's own code, copied
into the ritual file with what the moc writes for the class. They run
against the real target files. Where a check stands on a ritual the target
files here do not have yet, or on the Qt Wayland Compositor library this
machine lacks, it is skipped, saying so: the four horsemen build them.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ctypes
import ctypes.util
import os
import socket
import struct
import sys
import unittest
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException
from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG31QtWaylandCompositor(BaseTest):
  """QWaylandTextInputV3, on Qt's own code copied into its ritual file."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which a QObject wants."""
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
    except OSError as missing:
      self.skipTest('needs Qt\'s Wayland Compositor library: %s'
                    % str(missing)[:120])

  def _newTextInput(self) -> Any:
    """A compositor and a text input made of it, by Python."""
    from cutienator.QtWaylandCompositor import (QWaylandCompositor,
                                                QWaylandTextInputV3)
    compositor = self._orSkip(QWaylandCompositor)
    textInput = self._orSkip(
        lambda: QWaylandTextInputV3(compositor, compositor))
    return compositor, textInput

  def test_refused_before_cpp(self) -> None:
    """What Qt does not take is refused in Python."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtWaylandCompositor import QWaylandTextInputV3
    with self.assertRaises(TypeException):
      QWaylandTextInputV3(3, None)
    with self.assertRaises(TypeException):
      QWaylandTextInputV3(None, 'compositor')
    with self.assertRaises(TypeError):
      QWaylandTextInputV3()
    #  An object never made: each refusal comes before C++ is asked.
    unmade = QWaylandTextInputV3.__new__(QWaylandTextInputV3)
    with self.assertRaises(TypeException):
      unmade.add(None, 1, 1)
    with self.assertRaises(TypeException):
      unmade.add(5, 1.0, 1)
    #  C++ takes no bool for an address.
    with self.assertRaises(TypeException):
      unmade.add(True, 1, 1)
    with self.assertRaises(TypeException):
      unmade.focusSurfaceDestroyed(True)
    with self.assertRaises(ValueError):
      unmade.add(0, 1, 1)
    with self.assertRaises(OverflowError):
      unmade.add(-5, 1, 1)
    with self.assertRaises(OverflowError):
      unmade.add(2 ** 64, 1, 1)
    with self.assertRaises(OverflowError):
      unmade.add(5, -1, 1)
    with self.assertRaises(OverflowError):
      unmade.add(5, 2 ** 32, 1)
    with self.assertRaises(OverflowError):
      unmade.add(5, 1, 2 ** 31)
    with self.assertRaises(TypeException):
      unmade.setFocus(3)
    with self.assertRaises(TypeException):
      unmade.isSurfaceEnabled('surface')
    with self.assertRaises(TypeException):
      unmade.sendKeyEvent(None)
    with self.assertRaises(TypeException):
      unmade.sendInputMethodEvent(None)
    with self.assertRaises(TypeException):
      unmade.inputMethodQuery(1, QVariant())
    with self.assertRaises(TypeException):
      unmade.inputMethodQuery(Qt.InputMethodQuery.ImHints, 3)
    with self.assertRaises(TypeException):
      unmade.focusSurfaceDestroyed('resource')
    with self.assertRaises(OverflowError):
      unmade.focusSurfaceDestroyed(-1)

  def test_interface(self) -> None:
    """The Wayland interface and its name."""
    from cutienator.QtWaylandCompositor import QWaylandTextInputV3
    name = self._orSkip(QWaylandTextInputV3.interfaceName)
    self.assertEqual(name.data(), 'zwp_text_input_v3')
    address = QWaylandTextInputV3.interface()
    self.assertIsInstance(address, int)
    #  The first member of a 'wl_interface' is its name, as C has it.
    first = ctypes.c_char_p.from_address(address).value
    self.assertEqual(first, b'zwp_text_input_v3')

  def test_made_from_python(self) -> None:
    """Made by Python, of the meta-object copied into the ritual file, and
    added to its container once the events are run."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWaylandCompositor import QWaylandTextInputV3
    compositor, textInput = self._newTextInput()
    meta = textInput.metaObject()
    self.assertEqual(meta.className(), 'QWaylandTextInputV3')
    QCoreApplication.processEvents()
    self.assertIn(textInput, list(compositor.extensions()))
    found = compositor.extension(QWaylandTextInputV3.interfaceName())
    self.assertIs(found, textInput)

  def test_without_client(self) -> None:
    """The focus, the queries and the events with no client: Qt answers
    from the state of no text, and sends nothing."""
    from cutienator.QtCore import QEvent, QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent, QKeyEvent
    from cutienator.QtWaylandCompositor import QWaylandSurface
    compositor, textInput = self._newTextInput()
    self.assertIsNone(textInput.focus())
    self.assertFalse(textInput.isSurfaceEnabled(None))
    query = Qt.InputMethodQuery
    found = textInput.inputMethodQuery(query.ImCursorPosition, QVariant())
    self.assertEqual(found.value(), 0)
    found = textInput.inputMethodQuery(query.ImSurroundingText, QVariant())
    self.assertEqual(found.value(), '')
    found = textInput.inputMethodQuery(query.ImFont, QVariant())
    self.assertFalse(found.isValid())
    found = textInput.inputMethodQuery(
        query.ImTextAfterCursor, QVariant(3))
    self.assertEqual(found.value(), '')
    surface = QWaylandSurface()
    textInput.setFocus(surface)
    self.assertIs(textInput.focus(), surface)
    self.assertFalse(textInput.isSurfaceEnabled(surface))
    textInput.focusSurfaceDestroyed(None)
    self.assertIsNone(textInput.focus())
    textInput.setFocus(surface)
    textInput.setFocus(None)
    self.assertIsNone(textInput.focus())
    key = QKeyEvent(QEvent.Type.KeyPress, int(Qt.Key.Key_A.value),
                    Qt.KeyboardModifier.NoModifier, 'a')
    textInput.sendKeyEvent(key)
    event = QInputMethodEvent()
    event.setCommitString('x')
    textInput.sendInputMethodEvent(event)

  def _readEvents(self, wayland: Any, client: int, end: Any) -> List:
    """The events the compositor sent the client: (object, opcode, the
    words after them) for each."""
    wayland.wl_client_flush(client)
    end.settimeout(2.0)
    data = end.recv(65536)
    found = []
    while data:
      objectId, word = struct.unpack('<II', data[:8])
      size, opcode = word >> 16, word & 0xFFFF
      found.append((objectId, opcode, data[8:size]))
      data = data[size:]
    return found

  def test_with_a_client(self) -> None:
    """A Wayland client bound by 'add', given the focus on a surface of
    its own by 'setFocus', and sent the text of a key event: the client
    reads 'enter', 'commit_string' and 'done', then 'leave'."""
    from cutienator.QtCore import QEvent, Qt
    from cutienator.QtGui import QKeyEvent
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandSurface)
    compositor, textInput = self._newTextInput()
    path = ctypes.util.find_library('wayland-server')
    if path is None:
      self.skipTest('needs the Wayland server library')
    wayland = ctypes.CDLL(path)
    wayland.wl_client_create.restype = ctypes.c_void_p
    wayland.wl_client_create.argtypes = [ctypes.c_void_p, ctypes.c_int]
    wayland.wl_client_flush.argtypes = [ctypes.c_void_p]
    compositor.create()
    ours, theirs = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    self.addCleanup(ours.close)
    self.addCleanup(theirs.close)
    client = wayland.wl_client_create(
        compositor.display(), os.dup(ours.fileno()))
    self.assertTrue(client)
    #  Object 1 of a client is its display: Qt binds a number once.
    with self.assertRaises(ValueError):
      textInput.add(client, 1, 1)
    textInput.add(client, 0, 1)
    cuteClient = QWaylandClient.fromWlClient(compositor, client)
    #  Object 1 of a client is its display: 2 is the next it may name.
    surface = QWaylandSurface(compositor, cuteClient, 2, 4)
    textInput.setFocus(surface)
    self.assertIs(textInput.focus(), surface)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [0])
    self.assertEqual(struct.unpack('<I', events[0][2])[0], 2)
    key = QKeyEvent(QEvent.Type.KeyPress, int(Qt.Key.Key_A.value),
                    Qt.KeyboardModifier.NoModifier, 'a')
    textInput.sendKeyEvent(key)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [3, 5])
    length = struct.unpack('<I', events[0][2][:4])[0]
    self.assertEqual(events[0][2][4:4 + length], b'a\x00')
    textInput.setFocus(None)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [1])
    self.assertIsNone(textInput.focus())
