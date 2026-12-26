"""
WaylandServer is what the tests are built on that show a program of its own,
'tests/wayland_client.py', in a compositor of Python: it has the folder for
the socket, starts the program and speaks with it.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys
from ctypes import CDLL, c_uint32, c_void_p
from typing import Any, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QSize, QTimer
from cutienator.QtGui import QGuiApplication

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

HERE = os.path.dirname(os.path.abspath(__file__))


class WaylandServer(KeptTest, InFolder):
  """A test with a compositor, and a program that it shows."""

  __needed_parts__ = ('QtWaylandCompositor',)

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where Qt has what both sides need."""
    super().setUpClass()
    if not sys.platform.startswith('linux'):
      raise SkipTest('Wayland is there on Linux')
    for name in cls.__needed_parts__:
      if name not in Rituals.getInstalledParts():
        raise SkipTest('%s is not installed here' % name)
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setUp(self) -> None:
    """Sockets lie in the folder of the test."""
    super().setUp()
    before = os.environ.get('XDG_RUNTIME_DIR')
    os.chmod(self.folder, 0o700)
    os.environ['XDG_RUNTIME_DIR'] = self.folder
    if before is None:
      self.addCleanup(os.environ.pop, 'XDG_RUNTIME_DIR', None)
    else:
      self.addCleanup(os.environ.__setitem__, 'XDG_RUNTIME_DIR', before)
    self.said, self.rest, self.beat = [], b'', None  # type: Any

  def showOn(self, output: Any) -> None:
    """Gives a screen its size, and has it say that it shows what it is
    given: a program draws again only then."""
    from cutienator.QtWaylandCompositor import QWaylandOutputMode
    output.setSizeFollowsWindow(False)
    mode = QWaylandOutputMode(QSize(640, 480), 60000)
    output.addMode(mode, True)
    output.setCurrentMode(mode)

    def show() -> None:
      """Tells all that they were shown."""
      output.frameStarted()
      output.sendFrameCallbacks()

    self.beat = QTimer()
    self.beat.timeout.connect(show)
    self.beat.start(10)
    self.addCleanup(self.beat.stop)

  def startProgram(self, server: Any, shell: str, **more: str) -> Any:
    """Starts the program, which looks for one kind of shell, with more that
    is to stand in its environment. It ends with the test, and the
    compositor has nobody then."""
    env = dict(os.environ, QT_SCALE_FACTOR='1', QT_QPA_PLATFORM='wayland',
               WAYLAND_DISPLAY=bytes(server.socketName()).decode(),
               QT_WAYLAND_DISABLE_WINDOWDECORATION='1',
               QT_WAYLAND_SHELL_INTEGRATION=shell, QT_IM_MODULE='none')
    env.update(more)
    env['PYTHONPATH'] = os.pathsep.join(
        os.path.abspath(each) if each else os.getcwd() for each in sys.path)
    with open('errors.txt', 'wb') as errors:
      self.client = subprocess.Popen(
          [sys.executable, '-B', os.path.join(HERE, 'wayland_client.py')],
          stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors,
          env=env)
    os.set_blocking(self.client.stdout.fileno(), False)
    self.addCleanup(self.endProgram, server)
    return self.client

  def untilShown(self, isShown: Any) -> None:
    """Waits for the first picture of the program, which has to start. Only
    where Qt has nothing here to show it by is that no failure."""
    self.until(lambda: self.client.poll() is not None or isShown(), 60.)
    if self.client.poll() is not None:
      said = self.read('errors.txt').decode(errors='replace')
      if 'Could not find the Qt platform plugin "wayland"' in said:
        self.skipTest('no program can be shown by Wayland here')
      self.fail('the program ended with %d and said: %s' % (
          self.client.returncode, said[-2000:]))

  def endProgram(self, server: Any) -> None:
    """Has it end, by itself if it can."""
    self.client.stdin.close()
    try:
      self.until(lambda: self.client.poll() is not None)
    finally:
      self.client.kill()
      self.client.wait()
      self.client.stdout.close()
    self.until(lambda: not [*server.clients()])

  @staticmethod
  def resources(client: Any) -> List[int]:
    """Gives the address of each thing a program has here, which libwayland
    knows by numbers from 1 on."""
    library = CDLL('libwayland-server.so.0')
    library.wl_client_get_object.argtypes = c_void_p, c_uint32
    library.wl_client_get_object.restype = c_void_p
    found = [library.wl_client_get_object(client.client(), number)
             for number in range(1, 200)]
    return [each for each in found if each is not None]

  def tell(self, words: str) -> None:
    """Tells the program to do something."""
    self.client.stdin.write((words + '\n').encode())
    self.client.stdin.flush()

  def wait(self, *words: Any) -> List[Any]:
    """Waits until the program says something that begins so."""
    found = []  # type: List[Any]

    def look() -> bool:
      """Looks through all it has said."""
      data = self.client.stdout.read()
      if data:
        *lines, self.rest = (self.rest + data).split(b'\n')
        self.said.extend(json.loads(line) for line in lines)
      found.extend(
          each for each in self.said if each[:len(words)] == [*words])
      return bool(found)

    try:
      self.until(look)
    except AssertionError:
      self.fail('it said %r, and not %r' % (self.said, words))
    del self.said[:self.said.index(found[0]) + 1]
    return found[0]
