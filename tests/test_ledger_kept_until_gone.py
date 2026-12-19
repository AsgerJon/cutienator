"""
TestLedgerKeptUntilGone tests how long Python keeps its side of a QObject Qt
holds (the ledger's P123, 2026-12-16): until Qt has removed it, and no
longer. C++ tells which ones are gone, so that making one more costs the same
where thousands are kept: 4000 labels in a window took 16 seconds before, and
0.6 after.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import threading
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.work_test import BaseTest

from cutienator.occult import Rituals, Ugly
from cutienator.QtCore import QCoreApplication, QEvent, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, List


class TestLedgerKeptUntilGone(BaseTest):
  """Tests of the Python side of what Qt holds."""

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    from cutienator.QtWidgets import QApplication
    cls.app = QApplication.instance() or QApplication(sys.argv)

  def setUp(self) -> None:
    """What tests before left behind goes first."""
    self._settle()
    self.keeper = QObject()
    for _ in range(8):
      QObject(self.keeper)

  def tearDown(self) -> None:
    """Removes what the test made."""
    self.keeper.deleteLater()
    self._settle()

  @staticmethod
  def _settle() -> None:
    """Lets go of what nothing holds, and has Qt run its removals."""
    gc.collect()
    for _ in range(3):
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  def _removeWithWindow(self) -> Any:
    """Puts a label into a window by its layout, removes the window, and
    gives a weak reference to the Python side of the label."""
    from cutienator.QtWidgets import QLabel, QVBoxLayout, QWidget
    window, one = QWidget(), QLabel('a')
    QVBoxLayout(window).addWidget(one)
    ref = weakref.ref(one)
    del one
    gc.collect()
    self.assertIsNotNone(ref())
    window.deleteLater()
    del window
    self._settle()
    return ref

  @staticmethod
  def _countedRuns(call: Callable[[], Any]) -> int:
    """Says how many rituals a call runs."""
    with mock.patch.object(
        Rituals, 'callFrom', side_effect=Rituals.callFrom) as counted:
      call()
    return counted.call_count

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT QT REMOVED WITH ITS PARENT  # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_one_goes_as_the_next_is_handed_over(self) -> None:
    """A label Qt removed with its window is let go of as another one is
    put into a layout, and as an object is made with a parent."""
    from cutienator.QtWidgets import QLabel, QVBoxLayout, QWidget
    other, labels = QWidget(), [QLabel('a') for _ in range(9)]
    column = QVBoxLayout(other)
    for name, after in (
        ('put into a layout', lambda: column.addWidget(labels[0])),
        ('made with a parent', lambda: QObject(self.keeper))):
      with self.subTest(after=name):
        ref = self._removeWithWindow()
        after()
        gc.collect()
        self.assertIsNone(ref())

  def test_one_after_another_leaves_one(self) -> None:
    """C++ puts the next label where the last one was: of fifty put into a
    window that stays, and removed, the last alone is still there."""
    from cutienator.QtWidgets import QLabel, QVBoxLayout, QWidget
    window, refs = QWidget(), []
    column = QVBoxLayout(window)
    for _ in range(50):
      one = QLabel('a')
      column.addWidget(one)
      refs.append(weakref.ref(one))
      one.deleteLater()
      del one
      QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    gc.collect()
    self.assertLessEqual(sum(ref() is not None for ref in refs), 1)

  def test_one_at_the_address_of_a_user_gone(self) -> None:
    """What a user gone without a word used is let go of as another object
    is kept at its address."""
    ugly = QObject(self.keeper).uglySide
    used = QObject()
    used.uglySide.handOver(0)
    Ugly.takeHanded(0)
    address = ugly.getAddress()
    Ugly.__used_by__[address] = dict()
    Ugly.__user_watchers__[address] = Rituals.callFrom(
        'QtCore', Ugly.__watch_make_ritual__, address)
    used.uglySide.keepFor(address, 'a')
    ugly.__end_noted__ = False
    with mock.patch.object(Ugly, '_isUserGone', return_value=True):
      ugly._noteKept()
    self.assertNotIn(address, Ugly.__used_by__)
    self.assertIs(used.uglySide.isKept(), False)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHERE MANY ARE KEPT  # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_one_more_costs_the_same(self) -> None:
    """Making an object with a parent runs as many rituals where 1500 are
    kept as where a few are."""
    def make() -> None:
      """Makes one more."""
      QObject(self.keeper)

    make()
    few = self._countedRuns(make)
    for _ in range(1500):
      make()
    kept = len(Ugly.__kept_uglies__) + len(Ugly.__held_index__)
    self.assertGreater(kept, 1500)
    self.assertEqual(self._countedRuns(make), few)

  def test_one_of_many_goes_after_a_few_more(self) -> None:
    """Of 1500 kept, C++ looks at 512 at a time: one Qt removed is let go of
    after four more at the latest."""
    for _ in range(1500):
      QObject(self.keeper)
    refs = [self._removeWithWindow() for _ in range(5)]
    for _ in range(4):
      QObject(self.keeper)
    gc.collect()
    self.assertEqual([ref() for ref in refs], [None] * 5)

  def test_several_threads_at_once(self) -> None:
    """Four threads, each with objects of its own."""
    errors = []  # type: List[BaseException]

    def work() -> None:
      """Makes parents with children, and removes them."""
      try:
        for _ in range(10):
          outer = QObject()
          for _ in range(30):
            QObject(outer)
          self.assertEqual(len(outer.children()), 30)
          outer.deleteLater()
          del outer
          QCoreApplication.sendPostedEvents(
              None, QEvent.Type.DeferredDelete)
      except BaseException as error:
        errors.append(error)

    threads = [threading.Thread(target=work) for _ in range(4)]
    for one in threads:
      one.start()
    for one in threads:
      one.join()
    self.assertEqual(errors, [])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WHAT IS KEPT FOR ANOTHER OBJECT  # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_a_window_is_free_as_its_field_moves_in(self) -> None:
    """A window filtering a field is kept for it, and no more from the
    moment a layout puts the field into the window."""
    from cutienator.QtWidgets import QLineEdit, QVBoxLayout, QWidget
    window, field = QWidget(), QLineEdit()
    column = QVBoxLayout(window)
    field.installEventFilter(window)
    self.assertIs(window.uglySide.isKept(), True)
    column.addWidget(field)
    self.assertIs(window.uglySide.isKept(), False)
    gone = []  # type: List[str]
    window.destroyed.connect(lambda *_: gone.append('window'))
    del window, field, column
    self._settle()
    self.assertEqual(gone, ['window'])

  def test_a_window_is_free_as_the_layout_moves_in(self) -> None:
    """The same where the field gets its window with the whole layout."""
    from cutienator.QtWidgets import QLineEdit, QVBoxLayout, QWidget
    window, column = QWidget(), QVBoxLayout()
    for _ in range(3):
      field = QLineEdit()
      field.installEventFilter(window)
      column.addWidget(field)
    self.assertIs(window.uglySide.isKept(), True)
    window.setLayout(column)
    QObject(self.keeper)
    self.assertIs(window.uglySide.isKept(), False)

  def test_a_use_that_ends_inside_the_call(self) -> None:
    """Qt calls a function of the program while the window is being handed
    over, and that function makes an object: the use ends all the same."""
    class Own(QObject):
      """Makes an object as it gets a child."""

      def childEvent(self, event: Any) -> None:
        """Qt calls this inside 'setParent'."""
        QObject(keeper)
        super().childEvent(event)

    keeper, outer, inner = self.keeper, Own(), QObject()
    inner.installEventFilter(outer)
    self.assertIs(outer.uglySide.isKept(), True)
    inner.setParent(outer)
    self.assertIs(outer.uglySide.isKept(), False)

  def test_a_filter_gone_before_its_user(self) -> None:
    """A filter Qt removed is forgotten by what it filtered."""
    user, one = QObject(), QObject()
    user.installEventFilter(one)
    uses = Ugly.__used_by__[user.uglySide.getAddress()]
    self.assertEqual(len(uses), 1)
    one.deleteLater()
    self._settle()
    QObject(self.keeper)
    self.assertEqual(uses, dict())
