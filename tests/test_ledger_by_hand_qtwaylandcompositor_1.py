"""
TestLedgerByHandQtWaylandCompositor1 tests the functions of
QWaylandInputMethodControl written by hand on 2026-12-07 in place of their
stubs: the constructor, 'defaultSeatChanged', 'inputMethodEvent',
'inputMethodQuery', 'setEnabled', 'setSurface', 'surfaceDisabled',
'surfaceEnabled' and 'updateTextInput'. Qt's library keeps the class to
itself, and the text inputs whose functions it calls; their rituals stand
on Qt's own code, copied into the ritual file. The tests run them on the
control Qt makes for a surface and on one Python makes, with a Wayland
client over a socket pair that binds the text input of version 3 or 2 of
the protocol, as a real client does. Where a check stands on a ritual the
target files here do not have yet, or on the Qt Wayland Compositor
library or the Wayland server library this machine lacks, it is skipped,
saying so: the four horsemen build them.

The two functions of QWaylandOutput of the group,
'physicalSizeFollowsSize' and 'setPhysicalSizeFollowsSize', keep their
stubs: Qt declares them and defines them nowhere. The last test checks
that they say so.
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
  from typing import Any, Callable, Dict, List, Tuple

#  The numbers of the requests and events used here, in the order of
#  Wayland's protocol files.
GET_REGISTRY, BIND, GET_TEXT_INPUT = 1, 0, 1
V3_ENABLE, V3_DISABLE, V3_SET_SURROUNDING_TEXT, V3_COMMIT = 1, 2, 3, 7
V3_ENTER, V3_COMMIT_STRING, V3_DONE = 0, 3, 5
V2_ENABLE, V2_PREEDIT_STRING, V2_COMMIT_STRING = 1, 3, 6


def _app() -> Any:
  """Gives the QGuiApplication of the tests, made once."""
  from cutienator.QtGui import QGuiApplication
  found = QGuiApplication.instance()
  if found is None:
    found = QGuiApplication(sys.argv[:1])
  return found


class _Client:
  """A Wayland client of a compositor, made over a socket pair: what it
  sends is written on its end as libwayland writes it, and what the
  compositor sends it is read back."""

  def __init__(self, test: Any, compositor: Any) -> None:
    """Makes the client of 'compositor', which has been created."""
    path = ctypes.util.find_library('wayland-server')
    if path is None:
      test.skipTest('needs the Wayland server library')
    self.wayland = ctypes.CDLL(path)
    self.wayland.wl_client_create.restype = ctypes.c_void_p
    self.wayland.wl_client_create.argtypes = [ctypes.c_void_p,
                                              ctypes.c_int]
    self.wayland.wl_client_flush.argtypes = [ctypes.c_void_p]
    self.compositor = compositor
    ours, theirs = socket.socketpair(socket.AF_UNIX, socket.SOCK_STREAM)
    test.addCleanup(ours.close)
    test.addCleanup(theirs.close)
    self.end = theirs
    self.client = self.wayland.wl_client_create(
        compositor.display(), os.dup(ours.fileno()))
    test.assertTrue(self.client)
    self.globals = {}  # type: Dict[bytes, int]

  @staticmethod
  def text(value: bytes) -> bytes:
    """The bytes of a Wayland string: its length, then itself."""
    value = value + b'\x00'
    padding = b'\x00' * (-len(value) % 4)
    return struct.pack('<I', len(value)) + value + padding

  def send(self, objectId: int, opcode: int, body: bytes = b'') -> None:
    """Sends a request, and has the compositor read it."""
    word = ((8 + len(body)) << 16) | opcode
    self.end.sendall(struct.pack('<II', objectId, word) + body)
    self.compositor.processWaylandEvents()

  def events(self) -> List[Tuple[int, int, bytes]]:
    """The events the compositor sent: (object, opcode, the words after
    them) for each."""
    self.wayland.wl_client_flush(self.client)
    data = b''
    self.end.settimeout(0.5)
    try:
      while True:
        chunk = self.end.recv(65536)
        if not chunk:
          break
        data += chunk
        self.end.settimeout(0.05)
    except socket.timeout:
      pass
    found = []
    while data:
      objectId, word = struct.unpack('<II', data[:8])
      found.append((objectId, word & 0xFFFF, data[8:word >> 16]))
      data = data[word >> 16:]
    return found

  def readGlobals(self) -> None:
    """Asks for the registry, as object 2, and notes the number of each
    global it tells of."""
    self.send(1, GET_REGISTRY, struct.pack('<I', 2))
    for objectId, opcode, body in self.events():
      if objectId == 2 and opcode == 0:
        name, length = struct.unpack('<II', body[:8])
        self.globals[body[8:8 + length - 1]] = name

  def bind(self, interface: bytes, newId: int) -> None:
    """Binds the global 'interface', version 1, as object 'newId'."""
    body = (struct.pack('<I', self.globals[interface])
            + self.text(interface) + struct.pack('<II', 1, newId))
    self.send(2, BIND, body)


class TestLedgerByHandQtWaylandCompositor1(BaseTest):
  """QWaylandInputMethodControl, on Qt's own code copied into its ritual
  file."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, which the compositor wants."""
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

  def _textInputAt(self, seat: Any, cuteClass: type) -> Any:
    """The text input Qt made for 'seat', as a cute object of
    'cuteClass': its address is asked of the seat by the ritual of
    'QWaylandObject::extension', so that no cute object of another class
    stands for it first."""
    from cutienator.cute import CuteMixin
    name = cuteClass.interfaceName()
    address = seat.uglySide.call(
        'ritual_ZN14QWaylandObject9extensionERK10QByteArray',
        CuteMixin._valueOf(name),
    )
    self.assertTrue(address)
    return cuteClass._cuteAt(address)

  def _withVersion(self, version: int) -> Tuple[Any, _Client, Any]:
    """A compositor with the manager of text inputs of 'version', a
    client that binds the seat (3), the manager (4) and a text input of
    the seat (5), and its surface (6), made with Qt's control of the
    input method."""
    from cutienator.QtCore import QCoreApplication
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandCompositor,
                                                QWaylandSurface,
                                                QWaylandTextInputManager,
                                                QWaylandTextInputManagerV3)
    compositor = self._orSkip(QWaylandCompositor)
    if version == 3:
      manager = QWaylandTextInputManagerV3(compositor)
      interface = b'zwp_text_input_manager_v3'
    else:
      manager = QWaylandTextInputManager(compositor)
      interface = b'zwp_text_input_manager_v2'
    #  The manager is made at its first use, before the compositor.
    self._orSkip(manager.metaObject)
    compositor.create()
    QCoreApplication.processEvents()
    client = _Client(self, compositor)
    client.readGlobals()
    client.bind(b'wl_seat', 3)
    client.bind(interface, 4)
    client.send(4, GET_TEXT_INPUT, struct.pack('<II', 5, 3))
    client.events()
    cuteClient = QWaylandClient.fromWlClient(compositor, client.client)
    surface = QWaylandSurface(compositor, cuteClient, 6, 4)
    #  Kept as long as the test runs.
    self.manager = manager
    return compositor, client, surface

  def test_refused_before_cpp(self) -> None:
    """What Qt does not take is refused in Python."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtWaylandCompositor import (QWaylandInputMethodControl,
                                                QWaylandSurface)
    with self.assertRaises(TypeException):
      QWaylandInputMethodControl(None)
    with self.assertRaises(TypeException):
      QWaylandInputMethodControl('surface')
    #  An object never made: each refusal comes before C++ is asked.
    unmade = QWaylandInputMethodControl.__new__(QWaylandInputMethodControl)
    with self.assertRaises(TypeException):
      unmade.setEnabled(1)
    with self.assertRaises(TypeException):
      unmade.setEnabled(None)
    with self.assertRaises(TypeException):
      unmade.setSurface(None)
    with self.assertRaises(TypeException):
      unmade.setSurface(3)
    with self.assertRaises(TypeException):
      unmade.surfaceEnabled('surface')
    with self.assertRaises(TypeException):
      unmade.surfaceDisabled(3)
    with self.assertRaises(TypeException):
      unmade.inputMethodEvent(None)
    with self.assertRaises(TypeException):
      unmade.inputMethodQuery(1, QVariant())
    with self.assertRaises(TypeException):
      unmade.inputMethodQuery(Qt.InputMethodQuery.ImHints, 3)
    #  A surface no compositor initialized: Qt would read its compositor.
    alone = self._orSkip(QWaylandSurface)
    with self.assertRaises(ValueError):
      self._orSkip(lambda: QWaylandInputMethodControl(alone))

  def test_with_text_input_v3(self) -> None:
    """Qt's control of a surface whose client binds a text input of
    version 3: the queries, the event, the surface and the seat go
    through that text input as in C++."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent
    from cutienator.QtWaylandCompositor import (QWaylandInputMethodControl,
                                                QWaylandSurface,
                                                QWaylandTextInputV3)
    compositor, client, surface = self._withVersion(3)
    cuteClient = surface.client()
    other = QWaylandSurface(compositor, cuteClient, 7, 4)
    control = surface.inputMethodControl()
    self.assertEqual(control.metaObject().className(),
                     'QWaylandInputMethodControl')
    changes = []  # type: List[Any]
    control.enabledChanged.connect(lambda *args: changes.append(args))
    query = Qt.InputMethodQuery
    #  No text input has the surface in focus: an invalid QVariant.
    found = self._orSkip(
        lambda: control.inputMethodQuery(query.ImSurroundingText,
                                         QVariant()))
    self.assertFalse(found.isValid())
    textInput = self._textInputAt(compositor.defaultSeat(),
                                  QWaylandTextInputV3)
    self._orSkip(lambda: textInput.setFocus(surface))
    self.assertEqual([e[:2] for e in client.events()], [(5, V3_ENTER)])
    found = control.inputMethodQuery(query.ImSurroundingText, QVariant())
    self.assertTrue(found.isValid())
    self.assertEqual(found.value(), '')
    #  The client turns its text input on, with a text, for the surface.
    client.send(5, V3_ENABLE)
    client.send(5, V3_SET_SURROUNDING_TEXT,
                client.text(b'hello') + struct.pack('<ii', 5, 5))
    client.send(5, V3_COMMIT)
    self.assertTrue(control.enabled())
    self.assertEqual(changes, [(True,)])
    found = control.inputMethodQuery(query.ImSurroundingText, QVariant())
    self.assertEqual(found.value(), 'hello')
    found = control.inputMethodQuery(query.ImCursorPosition, QVariant())
    self.assertEqual(found.value(), 5)
    client.events()
    #  Another surface, which the text input has not turned on for.
    control.setSurface(other)
    self.assertFalse(control.enabled())
    control.setSurface(surface)
    self.assertTrue(control.enabled())
    self.assertEqual(changes, [(True,), (False,), (True,)])
    #  The event goes to the client, as the text it commits.
    event = QInputMethodEvent()
    event.setCommitString('x')
    control.inputMethodEvent(event)
    events = client.events()
    self.assertEqual([e[:2] for e in events],
                     [(5, V3_COMMIT_STRING), (5, V3_DONE)])
    self.assertEqual(events[0][2][4:5], b'x')
    #  The same seat again: the text input still has the surface on.
    control.defaultSeatChanged()
    self.assertTrue(control.enabled())
    #  Python's own control of the surface, on the copied meta-object,
    #  is told by Qt's text input when the client turns it off.
    mine = QWaylandInputMethodControl(surface)
    self.assertEqual(mine.metaObject().className(),
                     'QWaylandInputMethodControl')
    self.assertIs(mine.parent(), surface)
    self.assertFalse(mine.enabled())
    found = mine.inputMethodQuery(query.ImSurroundingText, QVariant())
    self.assertEqual(found.value(), 'hello')
    mine.setEnabled(True)
    self.assertTrue(mine.enabled())
    client.send(5, V3_DISABLE)
    client.send(5, V3_COMMIT)
    self.assertFalse(control.enabled())
    self.assertFalse(mine.enabled())

  def test_with_text_input_v2(self) -> None:
    """Qt's control of a surface whose client binds a text input of
    version 2: 'updateTextInput' leaves each signal of the text input
    connected once, as C++ does, and the event goes to that text
    input."""
    from cutienator.QtCore import QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent
    from cutienator.QtWaylandCompositor import QWaylandTextInput
    compositor, client, surface = self._withVersion(2)
    control = surface.inputMethodControl()
    textInput = self._textInputAt(compositor.defaultSeat(),
                                  QWaylandTextInput)
    self._orSkip(lambda: textInput.setFocus(surface))
    client.events()
    seen = []  # type: List[Any]
    control.updateInputMethod.connect(lambda *args: seen.append(args))
    event = QInputMethodEvent()
    event.setCommitString('x')
    textInput.sendInputMethodEvent(event)
    #  Qt's own connection, made as the control was made.
    self.assertEqual(len(seen), 1)
    self._orSkip(control.updateTextInput)
    control.updateTextInput()
    del seen[:]
    second = QInputMethodEvent()
    second.setCommitString('y')
    textInput.sendInputMethodEvent(second)
    self.assertEqual(len(seen), 1)
    client.events()
    #  The client enables the text input for the surface: Qt's library
    #  runs its own 'updateTextInput', and the control still hears each
    #  signal once.
    client.send(5, V2_ENABLE, struct.pack('<I', 6))
    client.events()
    del seen[:]
    again = QInputMethodEvent()
    again.setCommitString('w')
    textInput.sendInputMethodEvent(again)
    self.assertEqual(len(seen), 1)
    client.events()
    found = control.inputMethodQuery(
        Qt.InputMethodQuery.ImSurroundingText, QVariant())
    self.assertEqual(found.value(), 'xyw')
    third = QInputMethodEvent()
    third.setCommitString('z')
    control.inputMethodEvent(third)
    events = client.events()
    self.assertEqual([e[:2] for e in events],
                     [(5, V2_COMMIT_STRING), (5, V2_PREEDIT_STRING)])

  def test_without_text_input(self) -> None:
    """A control with no text input: Qt marks the event ignored, answers
    no query, and 'surfaceEnabled', 'surfaceDisabled' and 'setEnabled'
    act on the surface of the control alone."""
    from cutienator.QtCore import QCoreApplication, QVariant, Qt
    from cutienator.QtGui import QInputMethodEvent
    from cutienator.QtWaylandCompositor import (QWaylandClient,
                                                QWaylandCompositor,
                                                QWaylandSurface)
    compositor = self._orSkip(QWaylandCompositor)
    compositor.create()
    QCoreApplication.processEvents()
    client = _Client(self, compositor)
    cuteClient = QWaylandClient.fromWlClient(compositor, client.client)
    surface = QWaylandSurface(compositor, cuteClient, 2, 4)
    other = QWaylandSurface(compositor, cuteClient, 3, 4)
    control = surface.inputMethodControl()
    changes = []  # type: List[Any]
    queries = []  # type: List[Any]
    control.enabledChanged.connect(lambda *args: changes.append(args))
    control.updateInputMethod.connect(lambda *args: queries.append(args))
    self._orSkip(lambda: control.setEnabled(True))
    self.assertTrue(control.enabled())
    control.setEnabled(True)
    self.assertEqual(changes, [(True,)])
    self.assertEqual(len(queries), 1)
    control.surfaceDisabled(other)
    control.surfaceDisabled(None)
    self.assertTrue(control.enabled())
    control.surfaceDisabled(surface)
    self.assertFalse(control.enabled())
    control.surfaceEnabled(None)
    self.assertFalse(control.enabled())
    control.surfaceEnabled(surface)
    self.assertTrue(control.enabled())
    event = QInputMethodEvent()
    event.setCommitString('x')
    event.accept()
    self._orSkip(lambda: control.inputMethodEvent(event))
    self.assertFalse(event.isAccepted())
    found = control.inputMethodQuery(
        Qt.InputMethodQuery.ImSurroundingText, QVariant())
    self.assertFalse(found.isValid())
    control.updateTextInput()
    control.setSurface(other)
    self.assertFalse(control.enabled())
    control.setSurface(surface)
    control.setEnabled(True)
    control.defaultSeatChanged()
    self.assertFalse(control.enabled())

  def test_output_stubs_say_why(self) -> None:
    """The two functions Qt declares and defines nowhere keep their
    stubs, which say so."""
    from cutienator.QtWaylandCompositor import QWaylandOutput
    for name in ('physicalSizeFollowsSize', 'setPhysicalSizeFollowsSize'):
      with self.assertRaises(NotImplementedError) as caught:
        getattr(QWaylandOutput, name)()
      self.assertIn('defines it nowhere', str(caught.exception))
