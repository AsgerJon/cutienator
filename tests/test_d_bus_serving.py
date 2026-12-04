"""
TestDBusServing runs 'd_bus_serving_check.py', where a Python service
does what Qt's own ways do over D-Bus (QDBusContext, adaptors, 'call'
and 'asyncCall'), under a session bus of its own, as a program of its
own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import unittest

from worktoy.work_test import BaseTest

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(os.path.dirname(HERE), 'src')


@unittest.skipUnless(shutil.which('dbus-run-session')
                     and shutil.which('gdbus'),
                     'needs dbus-run-session and gdbus')
class TestDBusServing(BaseTest):
  """A Python service in Qt's own ways over D-Bus."""

  def test_serving(self) -> None:
    """Every check of 'd_bus_serving_check.py' passes; what it printed is
    the message when one does not."""
    environment = dict(os.environ)
    environment['QT_QPA_PLATFORM'] = 'offscreen'
    environment['PYTHONPATH'] = os.pathsep.join(
        [SOURCE, *filter(None, [environment.get('PYTHONPATH', '')])])
    done = subprocess.run(
        ('dbus-run-session', '--', sys.executable, '-B',
         os.path.join(HERE, 'd_bus_serving_check.py')),
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        universal_newlines=True, timeout=180, env=environment)
    self.assertEqual(done.returncode, 0, done.stdout)
