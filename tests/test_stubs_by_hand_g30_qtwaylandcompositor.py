"""
TestStubsByHandG30QtWaylandCompositor tests the functions of
QWaylandTextInput written by hand on 2026-12-06 in place of their stubs:
the constructor, 'add', 'focus', 'focusSurfaceDestroyed',
'inputMethodQuery', 'interface', 'interfaceName', 'isSurfaceEnabled',
'sendInputMethodEvent', 'sendInputPanelState', 'sendKeyEvent',
'sendLocale', 'sendModifiersMap', 'sendTextDirection' and 'setFocus'. Qt's
library keeps the whole class to itself; their rituals stand on Qt's own
code, copied into the ritual file with what the moc writes for the class,
over the functions of QWaylandTextInputPrivate that Qt's library offers.
They run against the real target files. Where a check stands on a ritual
the target files here do not have yet, or on the Qt Wayland Compositor
library this machine lacks, it is skipped, saying so: the four horsemen
build them.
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
  from typing import Any, Callable, List, Tuple

#  The numbers of the events of 'zwp_text_input_v2', in the order of
#  Wayland's text-input-unstable-v2.xml.
ENTER, LEAVE, INPUT_PANEL_STATE, PREEDIT_STRING = 0, 1, 2, 3
COMMIT_STRING, MODIFIERS_MAP, KEYSYM, LANGUAGE = 6, 9, 10, 11
TEXT_DIRECTION = 12


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class TestStubsByHandG30QtWaylandCompositor(BaseTest):
  """QWaylandTextInput, on Qt's own code copied into its ritual file."""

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
                                                QWaylandTextInput)
    compositor = self._orSkip(QWaylandCompositor)
    textInput = self._orSkip(
        lambda: QWaylandTextInput(compositor, compositor))
    return compositor, textInput

  def test_refused_before_cpp(self) -> None:
    """What Qt does not take is refused in Python."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtWaylandCompositor import QWaylandTextInput
    with self.assertRaises(TypeException):
      QWaylandTextInput(3, None)
    with self.assertRaises(TypeException):
      QWaylandTextInput(None, 'compositor')
    with self.assertRaises(TypeError):
      QWaylandTextInput()
    #  An object never made: each refusal comes before C++ is asked.
    unmade = QWaylandTextInput.__new__(QWaylandTextInput)
    with self.assertRaises(TypeException):
      unmade.add(None, 1, 1)
    with self.assertRaises(TypeException):
      unmade.add(5, 1.0, 1)
    with self.assertRaises(TypeException):
      unmade.add(5, 1, '1')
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
    with self.assertRaises(OverflowError):
      unmade.add(5, 1, -2 ** 31 - 1)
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
    with self.assertRaises(OverflowError):
      unmade.focusSurfaceDestroyed(2 ** 64)
    with self.assertRaises(TypeException):
      unmade.sendModifiersMap('Shift')
    with self.assertRaises(TypeException):
      unmade.sendModifiersMap(None)

  def test_interface(self) -> None:
    """The Wayland interface and its name."""
    from cutienator.QtWaylandCompositor import QWaylandTextInput
    name = self._orSkip(QWaylandTextInput.interfaceName)
    self.assertEqual(bytes(name), b'zwp_text_input_v2')
    address = QWaylandTextInput.interface()
    self.assertIsInstance(address, int)
    #  The first member of a 'wl_interface' is its name, as C has it.
    first = ctypes.c_char_p.from_address(address).value
    self.assertEqual(first, b'zwp_text_input_v2')

  def test_made_from_python(self) -> None:
    """Made by Python, of the meta-object copied into the ritual file, and
    added to its container once the events are run."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWaylandCompositor import QWaylandTextInput
    compositor, textInput = self._newTextInput()
    meta = textInput.metaObject()
    self.assertEqual(meta.className(), 'QWaylandTextInput')
    QCoreApplication.processEvents()
    self.assertIn(textInput, list(compositor.extensions()))
    found = compositor.extension(QWaylandTextInput.interfaceName())
    self.assertIs(found, textInput)

  def test_without_client(self) -> None:
    """The focus, the queries and the events with no client: Qt answers
    from the state of no text, and sends nothing; 'sendModifiersMap'
    raises, where Qt's code would read a client that is not there."""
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
    found = textInput.inputMethodQuery(query.ImQueryAll, QVariant())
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
    textInput.focusSurfaceDestroyed(0xdead)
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
    textInput.sendInputPanelState()
    textInput.sendLocale()
    textInput.sendTextDirection()
    with self.assertRaises(RuntimeError):
      textInput.sendModifiersMap(b'Shift\x00')

  def _newClient(self, compositor: Any) -> Tuple[Any, int, Any]:
    """The Wayland server library, a client of the compositor, made over
    a socket pair, and the end of the socket pair the client reads."""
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
    return wayland, client, theirs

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

  def _arrayOf(self, words: bytes) -> bytes:
    """The bytes of a Wayland array or text: its length, then itself."""
    length = struct.unpack('<I', words[:4])[0]
    return words[4:4 + length]

  def test_with_a_client(self) -> None:
    """A Wayland client bound by 'add', given the focus on a surface of
    its own by 'setFocus', and sent a key, the text of an input method
    event, a map of modifiers, the language, the direction of text and
    the state of the keyboard; then the focus taken away."""
    from cutienator.QtCore import QEvent, QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent, QKeyEvent
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandSurface)
    compositor, textInput = self._newTextInput()
    wayland, client, theirs = self._newClient(compositor)
    textInput.add(client, 0, 1)
    #  Qt sends the names of the modifiers when the client binds.
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [MODIFIERS_MAP])
    self.assertEqual(self._arrayOf(events[0][2]),
                     b'Shift\x00Control\x00Mod1\x00Mod4\x00')
    cuteClient = QWaylandClient.fromWlClient(compositor, client)
    #  Object 1 of a client is its display: 2 is the next it may name.
    surface = QWaylandSurface(compositor, cuteClient, 2, 4)
    textInput.setFocus(surface)
    self.assertIs(textInput.focus(), surface)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [
        ENTER, INPUT_PANEL_STATE, LANGUAGE, TEXT_DIRECTION])
    self.assertEqual(struct.unpack('<I', events[0][2][4:8])[0], 2)
    key = QKeyEvent(QEvent.Type.KeyPress, int(Qt.Key.Key_A.value),
                    Qt.KeyboardModifier.NoModifier, 'a')
    textInput.sendKeyEvent(key)
    wayland.wl_client_flush(client)
    theirs.settimeout(0.5)
    try:
      data = theirs.recv(65536)
    except socket.timeout:
      data = b''
    if data:
      #  With xkbcommon, the symbol of the key, as Qt's QXkbCommon makes
      #  it of the text: 'a' as 0x61, or as the symbol of the letter of
      #  Unicode 0x61, 0x1000061.
      objectId, word = struct.unpack('<II', data[:8])
      self.assertEqual(word & 0xFFFF, KEYSYM)
      symbol = struct.unpack('<I', data[12:16])[0]
      self.assertIn(symbol, (0x61, 0x1000061))
    seen = []  # type: List[Any]
    textInput.updateInputMethod.connect(lambda *args: seen.append(args))
    event = QInputMethodEvent()
    event.setCommitString('x')
    textInput.sendInputMethodEvent(event)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events],
                     [COMMIT_STRING, PREEDIT_STRING])
    self.assertEqual(self._arrayOf(events[0][2]), b'x\x00')
    #  Qt's own code emits the signal by the meta-object of Qt's library;
    #  the object has the copy, and the signal reaches Python all the same.
    self.assertEqual(len(seen), 1)
    query = Qt.InputMethodQuery
    found = textInput.inputMethodQuery(query.ImSurroundingText, QVariant())
    self.assertEqual(found.value(), 'x')
    textInput.sendModifiersMap(b'Control\x00Shift\x00')
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [MODIFIERS_MAP])
    self.assertEqual(self._arrayOf(events[0][2]), b'Control\x00Shift\x00')
    textInput.sendLocale()
    textInput.sendTextDirection()
    textInput.sendInputPanelState()
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events],
                     [LANGUAGE, TEXT_DIRECTION, INPUT_PANEL_STATE])
    textInput.setFocus(None)
    events = self._readEvents(wayland, client, theirs)
    self.assertEqual([e[1] for e in events], [LEAVE])
    self.assertIsNone(textInput.focus())

  def test_add_refused(self) -> None:
    """'add' raises where libwayland makes no object under the number,
    which Qt's code would read: a number the client names an object by
    already, as 1, its display, and one it has not asked for."""
    compositor, textInput = self._newTextInput()
    wayland, client, theirs = self._newClient(compositor)
    with self.assertRaises(ValueError):
      textInput.add(client, 1, 1)
    textInput.add(client, 0, 1)
    with self.assertRaises(ValueError):
      textInput.add(client, 12345, 1)

  def test_focus_without_compositor(self) -> None:
    """A text input made with no compositor: 'setFocus' raises where Qt's
    code would ask the compositor for a serial number to tell a client of
    the focus, and does nothing; where no client is told, it gives the
    focus as Qt does."""
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandCompositor,
                                                QWaylandSurface,
                                                QWaylandTextInput)
    compositor = self._orSkip(QWaylandCompositor)
    textInput = self._orSkip(lambda: QWaylandTextInput(None, None))
    wayland, client, theirs = self._newClient(compositor)
    self._orSkip(lambda: textInput.add(client, 0, 1))
    alone = QWaylandSurface()
    textInput.setFocus(alone)
    self.assertIs(textInput.focus(), alone)
    cuteClient = QWaylandClient.fromWlClient(compositor, client)
    surface = QWaylandSurface(compositor, cuteClient, 2, 4)
    with self.assertRaises(RuntimeError):
      textInput.setFocus(surface)
    self.assertIs(textInput.focus(), alone)
    textInput.setFocus(None)
    self.assertIsNone(textInput.focus())
