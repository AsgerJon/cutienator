"""
BusTest is what the tests of D-Bus are built on: it runs a bus of its own,
whose socket lies in a folder of its own, and joins it twice.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from typing import Any, Callable, Tuple
from unittest import SkipTest

from cutienator.QtCore import QCoreApplication
from cutienator.QtDBus import QDBusConnection

from tests.noted_test import NotedTest


class BusTest(NotedTest):
  """A test on a bus of its own, that nobody else is on."""

  #  Whether the bus also stands for the two buses of a machine.
  __stands_for_machine__ = False
  #  What is to be done when the tests are over, the last of it first.
  __later_calls__ = ()  # type: Tuple[Tuple[Callable, tuple], ...]

  @classmethod
  def setUpClass(cls) -> None:
    """Starts the bus, and joins it as 'one' and as 'two'."""
    super().setUpClass()
    if os.name == 'nt' or shutil.which('dbus-daemon') is None:
      raise SkipTest("the program 'dbus-daemon' is not there")
    cls.app = QCoreApplication.instance() or QCoreApplication([])
    try:
      cls.begin()
    except BaseException:
      cls.finish()
      raise

  @classmethod
  def tearDownClass(cls) -> None:
    """Leaves the bus, and ends it."""
    cls.finish()
    super().tearDownClass()

  @classmethod
  def later(cls, call: Callable, *args: Any) -> None:
    """Notes what is to be done when the tests are over. unittest has it
    from Python 3.8 on."""
    cls.__later_calls__ += ((call, args),)

  @classmethod
  def finish(cls) -> None:
    """Does what was noted."""
    while cls.__later_calls__:
      call, args = cls.__later_calls__[-1]
      cls.__later_calls__ = cls.__later_calls__[:-1]
      call(*args)

  @classmethod
  def begin(cls) -> None:
    """Starts the bus, and joins it."""
    held = tempfile.TemporaryDirectory()
    cls.later(held.cleanup)
    cls.folder = os.path.realpath(held.name)
    cls.address = 'unix:path=%s/bus' % cls.folder
    daemon = subprocess.Popen(
        ['dbus-daemon', '--session', '--nofork', '--nopidfile',
         '--print-address=1', '--address=' + cls.address],
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)

    def stop() -> None:
      """Ends the bus."""
      daemon.terminate()
      daemon.wait(30)
      daemon.stdout.close()

    cls.later(stop)
    if not daemon.stdout.readline().startswith(b'unix:'):
      raise SkipTest('no bus can be started here')
    if cls.__stands_for_machine__:
      for name in ('SESSION', 'SYSTEM'):
        cls.stand('DBUS_%s_BUS_ADDRESS' % name, cls.address)
    cls.one, cls.two = [cls.join(name) for name in ('one', 'two')]

  @classmethod
  def stand(cls, name: str, value: str) -> None:
    """Sets a word of the surroundings for as long as the tests run."""
    before = os.environ.get(name)

    def back() -> None:
      """As it was."""
      if before is None:
        os.environ.pop(name, None)
      else:
        os.environ[name] = before

    os.environ[name] = value
    cls.later(back)

  @classmethod
  def join(cls, name: str) -> Any:
    """Joins the bus by a name nobody else has in this program. Where Qt
    finds no library of D-Bus it gives a connection with no name."""
    whole = '%s %s' % (cls.__name__, name)
    out = QDBusConnection.connectToBus(cls.address, whole)
    if not out.name():
      raise SkipTest('Qt finds no library of D-Bus here')
    if not out.isConnected():
      raise AssertionError(out.lastError().message())
    cls.later(QDBusConnection.disconnectFromBus, whole)
    return out
