"""
TestDictOfASignal tests that a signal hands over a dict whatever its keys
are.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import threading
import unittest
from typing import TYPE_CHECKING

from worktoy.work_test import BaseTest

from cutienator.cute import CuteValue, Signal, Slot
from cutienator.QtCore import QCoreApplication, QObject, Qt

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class Sender(QObject):
  """Hands dicts on."""

  mapped = Signal(dict)
  whole = Signal(object)


class Hearer(QObject):
  """Takes them by a slot that names the type."""

  def __init__(self) -> None:
    """Nothing was heard yet."""
    QObject.__init__(self)
    self.got = []

  @Slot(dict)
  def hears(self, given: dict) -> None:
    """Notes one."""
    self.got.append(given)


class TestDictOfASignal(BaseTest):
  """The ledger's P279."""

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    cls.app = QCoreApplication.instance() or QCoreApplication(sys.argv[:1])

  def _sent(self, *dicts: Any) -> list:
    """What a slot gets of each, called at once, a turn of the loop later,
    and by a signal another thread sends."""
    sender, hearer = Sender(), Hearer()
    queued = Qt.ConnectionType.QueuedConnection
    sender.mapped.connect(hearer.hears)
    for each in dicts:
      sender.mapped.emit(each)
    sender.mapped.disconnect(hearer.hears)
    sender.mapped.connect(hearer.hears, queued)
    for each in dicts:
      sender.mapped.emit(each)
    self.app.processEvents()

    def sends() -> None:
      """Runs in another thread."""
      for each in dicts:
        sender.mapped.emit(each)

    thread = threading.Thread(target=sends)
    thread.start()
    thread.join(10)
    self.app.processEvents()
    return hearer.got

  def test_keys_that_are_no_text(self) -> None:
    """The slot gets the very dict of the program, as in PySide6."""
    given = [
        {1: 'a', 2: 'b'}, {(1, 2): [3]}, {'a': 1, None: 2},
        {3.5: {'b': {4: 5}}}, {Sender: object()}]
    got = self._sent(*given)
    self.assertEqual(len(got), 15)
    for one, other in zip(got, given * 3):
      self.assertIs(one, other)

  def test_keys_of_text(self) -> None:
    """These cross as a map of Qt, a new dict each time, as before."""
    given = [{}, {'a': 1, 'b': [None, 'c']}, {'': {'d': 2.5}}]
    got = self._sent(*given)
    self.assertEqual(got, given * 3)
    for one, other in zip(got, given * 3):
      self.assertIsNot(one, other)

  def test_by_a_signal_of_any_object(self) -> None:
    """A signal of 'object' hands either on."""
    sender, got = Sender(), []
    sender.whole.connect(got.append)
    for each in ({1: 2}, {'a': {2: 3}}):
      sender.whole.emit(each)
    self.assertEqual(got, [{1: 2}, {'a': {2: 3}}])

  def test_nothing_is_kept(self) -> None:
    """Once every copy of Qt's is gone, nothing holds the dict."""
    gc.collect()
    before = len(CuteValue.__python_objects__)
    self._sent({1: 2}, {(3,): 4})
    gc.collect()
    self.app.processEvents()
    self.assertEqual(len(CuteValue.__python_objects__), before)


if __name__ == '__main__':
  unittest.main()
