"""
TestBeneathOnWayland has a program show a window on a Wayland that this test
is itself, click into it, and asks the program what Wayland has beneath its
application and its screen. By hand: the interface is there on Wayland
alone, and gives addresses, which only Wayland's own library can read.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import sys
from typing import Any, Callable, List
from unittest import SkipTest

from cutienator.occult import Rituals
from cutienator.QtCore import QPointF, QSize, QTimer, Qt
from cutienator.QtGui import QGuiApplication, QWindow

from tests.in_folder import InFolder
from tests.kept_test import KeptTest

#  The program that is shown: it says what lies beneath it once it is up, and
#  once more when it is clicked.
SHOWN = '''
import ctypes, json, sys
from cutienator.QtCore import QTimer
from cutienator.QtGui import QColor, QGuiApplication, QNativeInterface
from cutienator.QtGui import QPainter, QRasterWindow

library = ctypes.CDLL('libwayland-client.so.0')
library.wl_proxy_get_class.restype = ctypes.c_char_p
library.wl_proxy_get_class.argtypes = [ctypes.c_void_p]
library.wl_display_get_fd.argtypes = [ctypes.c_void_p]


def name(address):
  """Has Wayland say of what class a thing is."""
  return address and library.wl_proxy_get_class(address).decode()


def tell(word):
  """Says all of it in one line."""
  one = app.nativeInterface(QNativeInterface.QWaylandApplication)
  screen = app.primaryScreen().nativeInterface(
      QNativeInterface.QWaylandScreen)
  print(json.dumps([word, {
      'display': library.wl_display_get_fd(one.display()) > 2,
      'compositor': name(one.compositor()), 'seat': name(one.seat()),
      'keyboard': name(one.keyboard()), 'pointer': name(one.pointer()),
      'touch': name(one.touch()), 'output': name(screen.output()),
      'keys': bool(one.xkbContext()), 'serial': one.lastInputSerial(),
      'same': one.lastInputSeat() == one.seat()}]), flush=True)


class Shown(QRasterWindow):
  """A window in one color."""

  def paintEvent(self, event):
    """Fills it."""
    painter = QPainter(self)
    painter.fillRect(0, 0, 200, 100, QColor(1, 2, 3))
    painter.end()

  def mousePressEvent(self, event):
    """Tells what is there now, and ends."""
    tell('clicked')
    QTimer.singleShot(0, app.quit)


app = QGuiApplication(sys.argv[:1])
window = Shown()
window.resize(200, 100)
window.show()
print(json.dumps(['up', {}]), flush=True)
QTimer.singleShot(0, lambda: tell('shown'))
app.exec()
'''


class TestBeneathOnWayland(KeptTest, InFolder):
  """QWaylandApplication and QWaylandScreen."""

  @classmethod
  def setUpClass(cls) -> None:
    """The application, where Qt has what both sides need."""
    super().setUpClass()
    if not sys.platform.startswith('linux'):
      raise SkipTest('Wayland is there on Linux')
    if 'QtWaylandCompositor' not in Rituals.getInstalledParts():
      raise SkipTest('QtWaylandCompositor is not installed here')
    cls.app = QGuiApplication.instance() or QGuiApplication(sys.argv[:1])

  def setRuntime(self, folder: Any) -> None:
    """Says where the sockets of Wayland are."""
    if folder is None:
      os.environ.pop('XDG_RUNTIME_DIR', None)
    else:
      os.environ['XDG_RUNTIME_DIR'] = folder

  def compositor(self) -> None:
    """Makes a compositor in the folder of the test."""
    from cutienator.QtWaylandCompositor import QWaylandCompositor
    from cutienator.QtWaylandCompositor import QWaylandOutput
    from cutienator.QtWaylandCompositor import QWaylandOutputMode
    from cutienator.QtWaylandCompositor import QWaylandXdgShell
    self.addCleanup(self.setRuntime, os.environ.get('XDG_RUNTIME_DIR'))
    os.chmod(self.folder, 0o700)
    self.setRuntime(self.folder)
    self.server, self.window = QWaylandCompositor(), QWindow()
    self.server.setSocketName(b'beneath')
    self.window.resize(640, 480)
    self.output = QWaylandOutput(self.server, self.window)
    self.output.setSizeFollowsWindow(False)
    mode = QWaylandOutputMode(QSize(640, 480), 60000)
    self.output.addMode(mode, True)
    self.output.setCurrentMode(mode)
    self.shell = QWaylandXdgShell(self.server)
    self.made = []  # type: List[Any]
    self.shell.toplevelCreated.connect(
        lambda top, surface: self.made.append(surface))
    self.server.create()
    self.beat = QTimer()
    self.beat.timeout.connect(self.shown)
    self.beat.start(10)

  def shown(self) -> None:
    """Tells all that they were shown."""
    self.output.frameStarted()
    self.output.sendFrameCallbacks()

  def start(self) -> subprocess.Popen:
    """Starts the program."""
    env = dict(os.environ, WAYLAND_DISPLAY='beneath',
               QT_QPA_PLATFORM='wayland', QT_IM_MODULE='none',
               QT_WAYLAND_DISABLE_WINDOWDECORATION='1',
               QT_WAYLAND_SHELL_INTEGRATION='xdg-shell',
               PYTHONPATH=os.pathsep.join(sys.path))
    with open('said', 'wb') as out, open('wrong', 'wb') as wrong:
      return subprocess.Popen(
          [sys.executable, '-B', '-c', SHOWN], stdout=out, stderr=wrong,
          env=env)

  def heard(self, count: int) -> Callable[[], bool]:
    """Gives what says whether the program has said so many lines, or is
    gone."""

    def look() -> bool:
      """Reads them."""
      lines = self.read('said').split(b'\n')[:-1]
      self.said = [json.loads(line) for line in lines]
      return len(lines) >= count or self.client.poll() is not None

    return look

  def test_beneath(self) -> None:
    """Each address is that of what Wayland says it is, and a click is the
    last thing that came in."""
    from cutienator.QtWaylandCompositor import QWaylandView
    self.compositor()
    self.client = self.start()
    try:
      self.until(self.heard(1))
      if not self.said:
        self.skipTest('no program can be shown by Wayland here')
      self.until(self.heard(2))
      self.assertIsNone(self.client.poll(), self.read('wrong').decode())
      self.until(lambda: self.made and self.made[0].surface().hasContent())
      view, seat = QWaylandView(), self.server.defaultSeat()
      view.setSurface(self.made[0].surface())
      view.setOutput(self.output)
      seat.sendMouseMoveEvent(view, QPointF(20.0, 30.0))
      seat.sendMousePressEvent(Qt.MouseButton.LeftButton)
      seat.sendMouseReleaseEvent(Qt.MouseButton.LeftButton)
      self.until(self.heard(3))
      self.until(lambda: self.client.poll() is not None)
    finally:
      self.client.kill()
      self.client.wait()
      self.beat.stop()
    self.assertEqual(
        [word for word, _ in self.said], ['up', 'shown', 'clicked'])
    for _, told in self.said[1:]:
      self.assertTrue(told['display'])
      for name, kind in (
          ('compositor', 'wl_compositor'), ('seat', 'wl_seat'),
          ('keyboard', 'wl_keyboard'), ('pointer', 'wl_pointer'),
          ('touch', 'wl_touch'), ('output', 'wl_output')):
        self.assertEqual(told[name], kind)
      self.assertTrue(told['keys'])
    first, last = (told for _, told in self.said[1:])
    #  Before anything came in there is no number, and no seat it came from.
    self.assertEqual((first['serial'], first['same']), (0, False))
    self.assertGreater(last['serial'], 0)
    self.assertTrue(last['same'])
