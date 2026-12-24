"""
Ledger P256: Python's collector runs while a class is being made, and what it
sets off makes another class. The first came out with parts of the second.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import subprocess
import sys
from typing import Any, Dict, List
from unittest import SkipTest, TestCase, mock

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from cutienator.QtCore import QObject, QPoint, QSize  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA
from cutienator.cute import MakingGuard, WAIT  # NOQA
from cutienator.cute._cute_space import CuteSpace  # NOQA
from cutienator.occult import Rituals  # NOQA
from worktoy.dispatch import Dispatcher, overload  # NOQA
from worktoy.mcls import BaseObject  # NOQA


class TestAClassMadeInside(TestCase):
  """The collector is run at every step of a class statement."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QApplication.instance() or QApplication([])

  def setUp(self) -> None:
    """What makes a class whenever the collector starts."""
    self.made = []  # type: List[type]
    self.busy = False
    own = Dispatcher.addSigFunc

    def collects(this: Any, *args: Any, **kwargs: Any) -> Any:
      """Runs the collector between two steps."""
      if not self.busy:
        gc.collect()
      return own(this, *args, **kwargs)

    def makes(phase: str, info: Dict[str, Any]) -> None:
      """Makes a class with functions of the same names."""
      if phase != 'start' or self.busy:
        return
      self.busy = True
      try:
        class Inner(QObject):
          """Another class."""

          @overload(str)
          def take(self, word: str) -> str:
            """Takes a text."""
            return 'inner'

          @overload(str)
          def __init__(self, word: str) -> None:
            QObject.__init__(self)

        self.made.append(Inner)
      finally:
        self.busy = False

    gc.callbacks.append(makes)
    self.addCleanup(gc.callbacks.remove, makes)
    patch = mock.patch.object(Dispatcher, 'addSigFunc', collects)
    patch.start()
    self.addCleanup(patch.stop)

  def test_a_cute_class(self) -> None:
    """Each function has its own signatures, and takes what they say."""

    class Outer(QObject):
      """Made while others are."""

      @overload()
      @overload(QPoint)
      def __init__(self, point: Any = None) -> None:
        QObject.__init__(self)
        self.point = point

      @overload(int)
      @overload(QPoint, QSize)
      def take(self, *args: Any) -> str:
        """Takes a number, or two things."""
        return 'outer'

      @overload(QSize)
      def give(self, size: QSize) -> int:
        """Another name."""
        return size.width()

    self.assertTrue(self.made)
    one = Outer(QPoint(1, 2))
    self.assertEqual(one.point, QPoint(1, 2))
    self.assertEqual(one.take(3), 'outer')
    self.assertEqual(one.take(QPoint(1, 1), QSize(2, 2)), 'outer')
    self.assertEqual(one.give(QSize(7, 8)), 7)
    with self.assertRaises(TypeError) as caught:
      one.take('text')
    self.assertIn('Outer.take', str(caught.exception))
    for name in ('__init__', 'take', 'give'):
      self.assertIs(vars(Outer)[name].getFieldOwner(), Outer)
    self.assertEqual(self.made[-1]('a').take('b'), 'inner')

  def test_a_class_of_worktoy(self) -> None:
    """One that has nothing of Qt is made by the same hooks."""

    class Plain(BaseObject):
      """No class of Qt."""

      @overload(int)
      def take(self, number: int) -> int:
        """Takes a number."""
        return number

      @overload(list)
      def take(self, items: list) -> int:
        """Takes a list."""
        return len(items)

    self.assertTrue(self.made)
    self.assertEqual(Plain().take(4), 4)
    self.assertEqual(Plain().take([1, 2]), 2)

  def test_a_late_class_made_in_a_body(self) -> None:
    """A signature naming a class that is made while the body still runs
    takes it: 'QRenderTargetOutput.setTexture' refused every texture."""
    own = {}

    def bring() -> None:
      """Makes the late class."""

      class P256Late(QObject):
        """Named before it is there."""

      own['late'] = P256Late

    class Waits(QObject):
      """Its body goes on after the class is made."""

      @overload(WAIT['P256Late'])
      def take(self, late: Any) -> str:
        """Takes one."""
        return 'late'

      bring()

    class Below(Waits):
      """One built on it."""

    late = own['late']()
    with mock.patch.object(
        CuteSpace, '_bringLateClass', lambda name: True):
      self.assertEqual(Below().take(late), 'late')
      self.assertEqual(Waits().take(late), 'late')
    self.assertEqual(Waits.getWaitingAt('take'), ())
    if 'Qt3DRender' in Rituals.getInstalledParts():
      from cutienator.Qt3DRender import QRenderTargetOutput, QTexture2D
      output, texture = QRenderTargetOutput(), QTexture2D()
      output.setTexture(texture)
      self.assertIs(output.texture(), texture)

  def test_a_signal_with_a_late_class(self) -> None:
    """C++ has another name for it than Python: 'connect' was refused where
    the program had not asked for a QMatrix3x3 before."""
    if 'Qt3DExtras' not in Rituals.getInstalledParts():
      raise SkipTest('Qt3DExtras is not installed here')
    script = '''
from cutienator.QtWidgets import QApplication
app = QApplication(['x'])
from cutienator.Qt3DExtras import QSpriteGrid
grid, told = QSpriteGrid(), []
grid.textureTransformChanged.connect(told.append)
grid.setRows(3)
grid.setColumns(2)
grid.setCurrentIndex(1)
from cutienator.QtGui import QMatrix3x3
assert told and all(isinstance(one, QMatrix3x3) for one in told)
'''
    out = subprocess.run(
        [sys.executable, '-B', '-c', script], stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=120)
    self.assertEqual(out.returncode, 0, out.stderr.decode()[-1500:])

  def test_it_comes_first(self) -> None:
    """The guard is asked before all that makes a class."""
    self.assertIs(gc.callbacks[0], MakingGuard._around)
    MakingGuard.begin()
    self.assertEqual(gc.callbacks.count(MakingGuard._around), 1)
