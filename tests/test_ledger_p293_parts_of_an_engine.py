"""
TestPartsOfAnEngine tests that what a QQmlEngine has and removes itself is
removed by nobody else, JavaScript among them, and is not its parent.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import os
import sys
import unittest
from typing import Any

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from worktoy.work_test import BaseTest  # NOQA

from cutienator.cute import Slot  # NOQA
from cutienator.occult import Rituals  # NOQA
from cutienator.QtCore import QCoreApplication, QEvent, QObject  # NOQA
from cutienator.QtWidgets import QApplication  # NOQA


class TestPartsOfAnEngine(BaseTest):
  """The ledger's P293."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtQml' not in Rituals.getInstalledParts():
      raise unittest.SkipTest('QtQml is not here')
    cls.app = QApplication.instance() or QApplication(sys.argv[:1])

  @staticmethod
  def _goes(one: Any) -> None:
    """Qt removes it."""
    one.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _kinds() -> tuple:
    """The two engines that have such parts."""
    from cutienator.QtQml import QQmlApplicationEngine, QQmlEngine
    return QQmlEngine, QQmlApplicationEngine

  def _collects(self, engine: Any) -> None:
    """JavaScript removes what nothing there names any more."""
    gc.collect()
    engine.collectGarbage()
    for _ in range(3):
      self.app.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def test_handed_to_javascript(self) -> None:
    """Of this engine, or of another one, which goes first or last."""
    for kind in self._kinds():
      for name in ('rootContext', 'networkAccessManager'):
        for isOwn in (True, False):
          for isFirst in (True, False):
            with self.subTest(kind=kind.__name__, name=name, isOwn=isOwn,
                              isFirst=isFirst):
              engine, other = kind(), kind()
              part = getattr(engine if isOwn else other, name)()
              engine.newQObject(part)
              self._collects(engine)
              self.assertFalse(part.uglySide.isGone())
              for each in (engine, other) if isFirst else (other, engine):
                self._goes(each)
              self.assertTrue(part.uglySide.isGone())

  def test_given_by_a_slot(self) -> None:
    """What a slot gives JavaScript is its own as well."""
    for kind in self._kinds():
      engine, other = kind(), kind()

      class Host(QObject):
        """Gives the context of the other engine."""

        @Slot()
        def part(self) -> QObject:
          """Called by JavaScript."""
          return other.rootContext()

      host = Host()
      engine.globalObject().setProperty('host', engine.newQObject(host))
      self.assertFalse(engine.evaluate('host.part() === null').isError())
      self._collects(engine)
      self.assertFalse(other.rootContext().uglySide.isGone())
      other.rootContext().setContextProperty('one', 5)
      self._goes(engine)
      self._goes(other)

  def test_it_is_not_the_parent(self) -> None:
    """Of the engine that has it, and it gets none."""
    for kind in self._kinds():
      engine = kind()
      for part in (engine.rootContext(), engine.networkAccessManager()):
        with self.assertRaises(ValueError):
          engine.setParent(part)
        with self.assertRaises(RuntimeError):
          part.setParent(QObject())
        with self.assertRaises(RuntimeError):
          part.deleteLater()
      self._goes(engine)

  def test_what_is_the_program_s(self) -> None:
    """JavaScript owns it as before, where it has no parent."""
    from cutienator.QtQml import QJSEngine, QQmlContext, QQmlEngine
    owns = QJSEngine.ObjectOwnership.JavaScriptOwnership
    engine = QQmlEngine()
    plain, below = QObject(), QQmlContext(engine)
    for one in (plain, below):
      value = engine.newQObject(one)
      self.assertIs(QJSEngine.objectOwnership(one), owns)
      self.assertTrue(value.isQObject())
    self._goes(engine)


if __name__ == '__main__':
  unittest.main()
