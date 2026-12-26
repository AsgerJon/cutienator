"""
CharonTest is what the test files written by dev_tooling.Charon are built on.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import math
import os
import sys
import tempfile
from typing import TYPE_CHECKING
from unittest import SkipTest

from cutienator.occult import Rituals

from worktoy.work_test import BaseTest

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class CharonTest(BaseTest):
  """A test whose right answers are those Qt gave in C++."""

  #  The class of the application Qt needs for the class that is tested, or
  #  None where it needs none.
  __needed_application__ = None  # type: Any

  @classmethod
  def setUpClass(cls) -> None:
    """Has the tests run in an empty folder of their own: a name of a file is
    one of nothing there. Makes the application, where there is none and one
    is needed. Skips them where the Qt of this machine has not the package
    they are of, as few have QtMqtt."""
    partName = (cls.__module__.split('.') + [''])[1]
    if partName in Rituals.getRitualParts() and (
        partName not in Rituals.getInstalledParts()):
      raise SkipTest('%s is not installed here' % partName)
    folder = tempfile.TemporaryDirectory()
    cls.addClassCleanup(folder.cleanup)
    cls.addClassCleanup(os.chdir, os.getcwd())
    os.chdir(folder.name)
    needed = cls.__needed_application__
    if needed is not None:
      cls.app = needed.instance() or needed(sys.argv[:1])
      if not isinstance(cls.app, needed):
        raise SkipTest('another test made another application')

  def tearDown(self) -> None:
    """Lets the web engine end the processes of the pages a test made: it
    does so while Qt works, which a test like these never has it do, and
    forty pages take 5,000 MB."""
    if 'cutienator.QtWebEngineCore' not in sys.modules:
      return
    from cutienator.QtCore import QCoreApplication, QEvent
    for name in ('one', 'other', 'oneHolder', 'otherHolder'):
      vars(self).pop(name, None)
    QCoreApplication.sendPostedEvents(
        None, QEvent.Type.DeferredDelete.value)
    QCoreApplication.processEvents()

  def takeForQts(self, *objects: Any) -> None:
    """
    Has objects a test made taken for such as Qt made itself, until the test
    ends: a function a class of a program can take over is asked by the
    ritual that asks the object, and not by the one 'super()' needs.

    Parameters
    ----------

    *objects : Any
      The objects, of a class of Qt and not of one of the program.
    """
    for each in objects:
      ugly = each.uglySide
      self.addCleanup(setattr, ugly, '__is_ours__', ugly.isOurs())
      setattr(ugly, '__is_ours__', False)

  @staticmethod
  def written(value: Any) -> Any:
    """Gives the bytes a QDataStream holds after a value was written into
    it."""
    from cutienator.QtCore import QByteArray, QDataStream, QIODevice
    out = QByteArray()
    stream = QDataStream(out, QIODevice.OpenModeFlag.WriteOnly)
    stream << value
    return out

  @staticmethod
  def debugged(value: Any) -> str:
    """Gives the text a QDebug writes for a value. Qt hands it over as the
    QDebug goes, so nothing may hold that any more."""
    from cutienator.QtCore import QByteArray, QDebug
    out = QByteArray()
    debug = QDebug(out)
    debug << value
    del debug
    if out.isEmpty():
      #  The frames of a class brought in on the way may hold it.
      gc.collect()
    return bytes(out).decode()

  @staticmethod
  def sign(number: int) -> int:
    """Gives -1, 0 or 1: all that the answer of a comparison means, whose
    size is another on each machine."""
    return (number > 0) - (number < 0)

  def assertEmits(self, signal: Any, handed: tuple, wanted: tuple) -> None:
    """
    Fails unless a function connected to a signal is called once as the
    signal is emitted, with what a function in C++ was given.

    Parameters
    ----------

    signal : Any
      The signal of an object, as 'one.clicked'.

    handed : tuple
      What the signal is emitted with.

    wanted : tuple
      What the function gets.
    """
    got = []

    def take(*args) -> None:
      """Notes what the signal carried."""
      got.append(args)

    signal.connect(take)
    signal.emit(*handed)
    signal.disconnect(take)
    self.assertEqual(len(got), 1, 'the function was not called once')
    self.assertEqual(len(got[0]), len(wanted), '%r' % (got[0],))
    for given, each in zip(got[0], wanted):
      self.assertAnswer(given, each)

  def assertAnswer(self, given: Any, wanted: Any) -> None:
    """
    Fails unless the answer is the wanted one, and of its type: 3 is not 3.0,
    and 1 is not True. The last digits of a number with a fraction are left
    to the machine.

    Parameters
    ----------

    given : Any
      What cutienator gave.

    wanted : Any
      What Qt gave in C++.
    """
    self.assertIs(type(given), type(wanted), '%r and %r' % (given, wanted))
    if isinstance(wanted, float) and not math.isnan(wanted):
      if math.isclose(given, wanted, rel_tol=1e-12, abs_tol=1e-12):
        return
    if wanted == wanted or given == given:
      self.assertEqual(given, wanted)
