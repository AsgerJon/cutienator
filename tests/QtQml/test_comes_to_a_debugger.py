"""
TestComesToADebugger has a program of its own come to a debugger that waits
for it in a file of its folder. By hand: it changes what a whole program
shares, so the test starts one more program.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import socket
import subprocess
import sys
from unittest import SkipTest

from cutienator.QtCore import QLibraryInfo
from cutienator.occult import Rituals

from tests.in_folder import InFolder

CODE = """import os, sys
from cutienator.QtCore import QCoreApplication
from cutienator.QtQml import QQmlDebuggingEnabler as Door, QQmlEngine
app = QCoreApplication(sys.argv[:1])
Door.enableDebugging(False)
print(Door.connectToLocalDebugger(
    sys.argv[1], Door.StartMode.DoNotWaitForClient), flush=True)
engine = QQmlEngine()
sys.stdin.readline()
os._exit(0)
"""


class TestComesToADebugger(InFolder):
  """QQmlDebuggingEnabler.connectToLocalDebugger."""

  @classmethod
  def setUpClass(cls) -> None:
    """The package has to be there, and such a file as well."""
    super().setUpClass()
    if 'QtQml' not in Rituals.getInstalledParts():
      raise SkipTest('QtQml is not installed here')
    if not hasattr(socket, 'AF_UNIX') or sys.platform == 'win32':
      raise SkipTest('Qt comes by a pipe with a name there')
    folder = os.path.join(QLibraryInfo.path(
        QLibraryInfo.LibraryPath.PluginsPath), 'qmltooling')
    names = os.listdir(folder) if os.path.isdir(folder) else []
    for part in ('qmldbg_server', 'qmldbg_local'):
      if not [each for each in names if part in each]:
        raise SkipTest('this Qt has no part that comes to a debugger')

  def test_comes(self) -> None:
    """It says that it began, and is there."""
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as door:
      door.bind('door')
      door.listen(1)
      door.settimeout(60.0)
      made = subprocess.Popen(
          [sys.executable, '-c', CODE, '%s/door' % self.folder],
          stdin=subprocess.PIPE, stdout=subprocess.PIPE,
          stderr=subprocess.PIPE)
      try:
        self.assertEqual(made.stdout.readline().strip(), b'True')
        guest, _ = door.accept()
        guest.close()
        out, words = made.communicate(b'\n', timeout=60)
      finally:
        made.kill()
        made.wait()
        for each in (made.stdin, made.stdout, made.stderr):
          each.close()
    self.assertEqual((out, made.returncode), (b'', 0))
    self.assertIn(b'Connecting to socket', words)
