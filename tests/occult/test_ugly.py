"""
TestUgly tests what stands for a C++ object where two things come at once:
Qt removes an object while Python looks at it, another thread was first, or
nothing is left of what was noted. Those moments are made here one by one,
with stand-ins where a real one lasts no longer than a step. The everyday use
is in 'test_occult_ugly' and the tests of the ledger.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import sys
import threading
import weakref
from types import SimpleNamespace
from typing import TYPE_CHECKING
from unittest import SkipTest
from unittest.mock import Mock, patch

from worktoy.work_test import BaseTest

from cutienator.QtCore import QCoreApplication, QEvent, QObject
from cutienator.QtCore import QStringListModel
from cutienator.cute import CuteMixin
from cutienator.occult import Rituals, SceneUgly, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

RECT = 'ritual_ZNK17QGraphicsRectItem4rectEv'


class TestUgly(BaseTest):
  """Tests of 'Ugly'."""

  #@ HELPERS

  @classmethod
  def setUpClass(cls) -> None:
    """The one application of the tests."""
    if 'QtWidgets' not in Rituals.getInstalledParts():
      raise SkipTest('QtWidgets is not installed here')
    from cutienator.QtWidgets import QApplication
    cls.app = QCoreApplication.instance() or QApplication(sys.argv[:1])
    if not isinstance(cls.app, QApplication):
      raise SkipTest('another test made another application')

  @staticmethod
  def _remove(target: Any) -> None:
    """Has Qt remove an object now."""
    target.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)

  @staticmethod
  def _bare(address: int = 0x1000) -> Ugly:
    """Gives an Ugly of an address nothing is at, with no cute side: nothing
    is ever run on it."""
    ugly = Ugly()
    ugly.setPartName('QtCore')
    ugly.setAddress(address)
    return ugly

  @staticmethod
  def _answering(**answers: Any) -> Any:
    """Has rituals answer in turn, by the end of their names; any other runs
    as it does."""
    call = Rituals.callFrom

    def run(partName: str, name: str, *args: Any) -> Any:
      """Answers."""
      for end, given in answers.items():
        if name == getattr(Ugly, end):
          return given.pop(0)
      return call(partName, name, *args)

    return patch.object(Rituals, 'callFrom', run)

  def _viewed(self) -> tuple:
    """Gives a model and the view that uses it."""
    from cutienator.QtWidgets import QListView
    view, model = QListView(), QStringListModel(['a'])
    view.setModel(model)
    return view, model

  #@ WITH NO CUTE SIDE

  def test_no_cute_side(self) -> None:
    """One no cute object was given to yet is kept by nothing, holds nothing
    and has nothing of the program."""
    ugly = self._bare()
    self.assertIsNone(ugly._liveSide())
    self.assertIsNone(ugly._keepWhereHeld())
    self.assertIsNone(ugly._holdHanded([]))
    self.assertIsNone(ugly.letGo())
    self.assertIsNone(ugly.dropOneTaken(b'none'))
    self.assertIsNone(ugly._dropSide(1, ugly, None))
    self.assertIs(ugly.isKept(), False)

  def test_words_of_one_that_is_emptied(self) -> None:
    """The words name the class where a cute object is still there."""
    ugly = self._bare(0x2000)
    ugly.setEmptied('it was ended')
    with self.assertRaises(RuntimeError) as caught:
      ugly.getAddress()
    self.assertIn('The C++ object at 0x2000 holds nothing any more', str(
        caught.exception))
    #  Qt removes what holds nothing any more: that says no more of it.
    ugly.endByQt()
    with self.assertRaises(RuntimeError) as caught:
      ugly.getAddress()
    self.assertIn('it was ended', str(caught.exception))
    other = self._bare(0x3000)
    other.endByQt()
    with self.assertRaises(RuntimeError) as caught:
      other.getAddress()
    self.assertIn('Qt has removed the C++ object at 0x3000 that this stood',
                  str(caught.exception))

  #@ THE END OF AN OBJECT

  def test_end_told_of(self) -> None:
    """The end of an object is told to every Ugly beside the first, and what
    goes wrong is raised where Python was."""
    told = []
    twin = SimpleNamespace(endByQt=lambda: told.append(1))
    Ugly.__made_beside__[0x4000] = (lambda: None, lambda: twin)
    Ugly.noteEnd(0x4000)
    self.assertEqual(told, [1])
    self.assertNotIn(0x4000, Ugly.__made_beside__)

    def fails() -> None:
      """Raises."""
      raise KeyError('wrong')

    Ugly.__made_beside__[0x4000] = (fails,)
    Ugly.noteEnd(0x4000)
    with self.assertRaises(KeyError):
      QObject().objectName()

  def test_part_asked_to_tell(self) -> None:
    """A part of Qt is asked to tell of the end of its objects once, as the
    first of them is to be told of."""
    from cutienator.QtWidgets import QTreeWidgetItem
    item = QTreeWidgetItem()
    ugly = item.uglySide
    tells = ugly.haveTell('QTreeWidgetItem')
    with patch.object(Ugly, 'startTelling') as start:
      with patch.dict(Ugly.__end_calls__, clear=True):
        self.assertIs(ugly.haveTell('QTreeWidgetItem'), tells)
      start.assert_called_once_with('QtWidgets')
      start.reset_mock()
      self.assertIs(ugly.haveTell('QTreeWidgetItem'), tells)
      start.assert_not_called()

  def test_telling_stops_last(self) -> None:
    """As Python ends C++ tells of ends no more, but only once no QObject is
    left that Python removes."""
    told = []

    def call(partName: str, name: str, *args: Any) -> None:
      """Notes who is told; Python's collector asks for more at any time."""
      if name == 'ritual_cute_tell_ends':
        told.append((partName, *args))

    with patch.object(Rituals, 'callFrom', call), patch.object(
        Rituals, 'stopOrders') as stop:
      with patch.object(CuteMixin, '__finish_noted__', True):
        with patch.object(Ugly, '__taken_ended__', False):
          Ugly.stopTelling()
        self.assertEqual((told, stop.call_count), ([], 0))
        with patch.object(Ugly, '__taken_ended__', True):
          with patch.dict(Ugly.__end_calls__, {'QtGui': None}, clear=True):
            Ugly.stopTelling()
    self.assertEqual(told, [('QtGui', None)])
    self.assertEqual(stop.call_count, 1)

  def test_functions_taken_back_as_python_ends(self) -> None:
    """The functions of the program are taken back from every object that is
    still there, and not from one Qt has removed."""
    def one(isGone: bool) -> Any:
      """Stands for one."""
      return SimpleNamespace(
          __taken_keys__={b'f': ()}, isWatched=lambda: True,
          isEmptied=lambda: False, isGone=lambda: isGone, _dropTaken=Mock())

    there, gone = one(False), one(True)
    with patch.object(Ugly, '__by_address__', {1: there, 2: gone}):
      with patch.object(Ugly, '__taken_ended__', False):
        with patch.object(Ugly, 'stopTelling') as stop, patch.object(
            SceneUgly, 'endTelling') as end:
          Ugly.endTaken()
    self.assertEqual(there._dropTaken.call_count, 1)
    self.assertEqual(gone._dropTaken.call_count, 0)
    self.assertEqual((stop.call_count, end.call_count), (1, 1))

  #@ WHO USES IT, AND WHOSE CHILD IT IS

  def test_use_that_is_over(self) -> None:
    """The end of a user nothing is noted of is no fault, and an object goes
    once each that used it is gone."""
    self.assertIsNone(Ugly.endUses(0x5000))
    one = QObject()
    ugly, where = one.uglySide, one._addressAs('QObject')
    self.assertIs(Ugly.isGoingAt(where), False)
    with patch.object(ugly, '__kept_for__', {(0x5000, 'key')}):
      self.assertIs(Ugly.isGoingAt(where), True)

  def test_parent_that_cannot_hold(self) -> None:
    """A parent holds the cute object of its child, but not while it is being
    placed itself, goes this moment, or was ended."""
    parent = QObject()
    child = QObject(parent)
    ugly, where = child.uglySide, parent._addressAs('QObject')
    self.assertEqual(ugly._findHolder(None), (parent.uglySide, parent))
    self.assertIsNone(ugly._findHolder(where))
    with patch.object(Ugly, '__placing__', {where}):
      self.assertIsNone(ugly._findHolder(None))
    with patch.object(Ugly, '__by_address__', {}):
      with patch.object(QObject, '_cuteAt', return_value=None):
        self.assertIsNone(ugly._findHolder(None))
    with patch.object(parent.uglySide, 'isEmptied', return_value=True):
      self.assertIsNone(ugly._findHolder(None))

  def test_view_that_cannot_hold(self) -> None:
    """A view holds the cute object of its model, but not once it was
    ended."""
    view, model = self._viewed()
    ugly, where = model.uglySide, view._addressAs('QObject')
    self.assertEqual(ugly._findUsers(None), {where: (view.uglySide, view)})
    with patch.object(view.uglySide, 'isEmptied', return_value=True):
      self.assertIsNone(ugly._findUsers(None))

  def test_held_by_another_since(self) -> None:
    """What was noted of who holds an object is let go of where it is of this
    one, and left where another stands there by now."""
    view, model = self._viewed()
    ugly, index = model.uglySide, Ugly.__held_index__
    where, other = model._addressAs('QObject'), self._bare(0x6000)
    self.assertIs(index[where], ugly)
    users = ugly._findUsers(None)
    ugly.__kept_side__ = model
    with patch.dict(Ugly.__kept_uglies__, {where: other}):
      ugly._holdByUsers(users, model)
      self.assertIs(Ugly.__kept_uglies__[where], other)
    self.assertIsNone(ugly.__kept_side__)
    index[where] = other
    ugly._unuse()
    self.assertIs(index[where], other)
    index[where] = ugly
    ugly._holdByUsers(users, model)
    ugly.__holder_ugly__ = other
    ugly._unuse()
    self.assertIs(index[where], ugly)
    ugly.__holder_ugly__ = None
    ugly._holdByUsers(users, model)
    self.assertIs(vars(view)['__held_sides__'][where], model)
    view.uglySide._dropSide(where, other, other)
    self.assertIs(vars(view)['__held_sides__'][where], model)

  def test_child_held_by_another_since(self) -> None:
    """The same of a child, whose parent holds it."""
    parent = QObject()
    child = QObject(parent)
    ugly, index = child.uglySide, Ugly.__held_index__
    where, other = child._addressAs('QObject'), self._bare(0x7000)
    self.assertIs(ugly.__holder_ugly__, parent.uglySide)
    ugly.__kept_side__ = child
    with patch.dict(Ugly.__kept_uglies__, {where: other}):
      ugly._holdIn(parent.uglySide, parent, child)
      self.assertIs(Ugly.__kept_uglies__[where], other)
    index[where] = other
    ugly._unhold()
    self.assertIs(index[where], other)
    self.assertIsNone(ugly.__holder_ugly__)
    del index[where]
    ugly._keepWhereHeld()
    self.assertIs(ugly.__holder_ugly__, parent.uglySide)

  def test_holder_that_went(self) -> None:
    """Once what held others went, each is kept elsewhere: one held by
    another since is left, and one whose cute side went too has the functions
    of the program taken back."""
    def one(**about: Any) -> Any:
      """Stands for one that was held."""
      return SimpleNamespace(**{**dict(
          __users_holding__=None, __holder_ugly__=None, __held_in__=None,
          isGone=lambda: False, isEmptied=lambda: False,
          _liveSide=lambda: 'side', _dropTaken=Mock(),
          _keepWhereHeld=Mock()), **about})

    holder = SimpleNamespace(__cpp_address__=9)
    stays, moved = one(__holder_ugly__=holder), one()
    empty = one(__holder_ugly__=holder, _liveSide=lambda: None)
    used = one(__users_holding__={9: holder})
    shared = one(__users_holding__={9: holder, 8: 'another'})
    holder.__held_uglies__ = {
        1: stays, 2: moved, 3: empty, 4: used, 5: shared}
    with patch.object(Ugly, '__held_index__', {1: stays, 3: moved}):
      Ugly._holderGone(holder)
      self.assertEqual(Ugly.__held_index__, {3: moved})
    stays._keepWhereHeld.assert_called_once_with(9)
    used._keepWhereHeld.assert_called_once_with(9)
    self.assertEqual(moved._keepWhereHeld.call_count, 0)
    self.assertEqual(shared._keepWhereHeld.call_count, 0)
    self.assertEqual(shared.__users_holding__, {8: 'another'})
    self.assertEqual(empty._keepWhereHeld.call_count, 0)
    self.assertEqual(empty._dropTaken.call_count, 1)

  def test_moved_and_gone(self) -> None:
    """An object Qt gave another parent and removed right after is kept
    nowhere."""
    def one(isGone: bool) -> Any:
      """Stands for one that was moved."""
      return SimpleNamespace(
          isKept=lambda: True, isEmptied=lambda: False,
          isGone=lambda: isGone, _keepWhereHeld=Mock())

    there, gone = one(False), one(True)
    with patch.object(Ugly, '__kept_uglies__', {1: there, 2: gone}):
      with self._answering(__next_moved_ritual__=[1, 2, 3, None]):
        Ugly.settleMoves()
    self.assertEqual(there._keepWhereHeld.call_count, 1)
    self.assertEqual(gone._keepWhereHeld.call_count, 0)

  def test_users_that_are_over(self) -> None:
    """What a user that Qt removed used is let go of as the next is kept."""
    with patch.object(Ugly, '__used_by__', {7: {}, 8: {}}), patch.object(
        Ugly, '_isUserGone', side_effect=lambda user: user == 7):
      with patch.object(Ugly, 'endUses') as end:
        with self._answering(__next_gone_ritual__=[None],
                             __next_over_ritual__=[7, 8, None]):
          Ugly.releaseGone()
    end.assert_called_once_with(7)

  #@ WHAT IS HANDED OVER

  def test_handed_over_and_gone(self) -> None:
    """What was noted for a call is given to the call of its own thread,
    where it is still there."""
    here, alive, dead = threading.get_ident(), self._bare(), lambda: None
    noted = {1: (here, weakref.ref(alive)), 2: (here, dead),
             3: (here + 1, weakref.ref(alive))}
    for name, take in (('__handed_over__', Ugly.takeHanded),
                       ('__handed_loose__', Ugly.takeLoose)):
      with self.subTest(name=name):
        with patch.object(Ugly, name, dict(noted)):
          self.assertEqual(take(1, 2, 3, 4, 'text'), [alive])
          self.assertEqual(getattr(Ugly, name), {})

  def test_notes_of_what_is_gone(self) -> None:
    """Where many are noted, those that are gone are let go of."""
    here, alive = threading.get_ident(), self._bare()
    noted = {1: (here, weakref.ref(alive)), 2: (here, lambda: None)}
    with patch.object(Ugly, '__handed_loose__', noted):
      with patch.object(Ugly, '__loose_room__', 1):
        self.assertEqual(Ugly.takeLoose(), [])
        self.assertEqual(Ugly.__loose_room__, 256)
      self.assertEqual([*noted], [1])

  def test_given_back(self) -> None:
    """What a refused call was handed is what it was before; one that is gone
    is left, and one that was nobody's stays so."""
    gone, bare = QObject(), self._bare(0x8000)
    self._remove(gone)
    ugly = gone.__ugly_side__
    self.assertIsNone(Ugly.giveBack([ugly, bare]))
    self.assertIs(ugly.isGone(), True)
    self.assertIs(bare.isOwned(), False)

  def test_made_or_called_with_what_is_gone(self) -> None:
    """An object made with another that Qt removed meanwhile uses nothing,
    and after a call that removed the object itself nothing is noted."""
    one, gone = QObject(), QObject()
    self._remove(gone)
    where = one._addressAs('QObject')
    one.uglySide.settleMade([gone.__ugly_side__])
    self.assertNotIn(where, Ugly.__used_by__)
    before = dict(Ugly.__used_by__)
    self.assertIsNone(gone.__ugly_side__._settleCall(
        'ritual_none', (), False, [one.uglySide], []))
    self.assertEqual(Ugly.__used_by__, before)

  def test_call_broken_off(self) -> None:
    """Where the program breaks a call off, as by 'Ctrl+C', that is raised,
    and nothing is settled of what was handed over."""
    from cutienator.QtWidgets import QTreeWidgetItem
    parent, child = QTreeWidgetItem(), QTreeWidgetItem()
    call = Rituals.callFrom

    def breaking(partName: str, name: str, *args: Any) -> Any:
      """Breaks 'addChild' off."""
      if 'addChild' in name:
        raise KeyboardInterrupt('stop')
      return call(partName, name, *args)

    with patch.object(Ugly, '_settleCall') as settle:
      with patch.object(Rituals, 'callFrom', breaking):
        with self.assertRaises(KeyboardInterrupt):
          parent.addChild(child)
      self.assertEqual(settle.call_count, 0)
    self.assertEqual(parent.childCount(), 0)

  def test_ritual_of_the_other_half(self) -> None:
    """A ritual run on an object with two halves runs on the half its name
    is of."""
    from cutienator.QtCore import QRectF
    from cutienator.QtWidgets import QGraphicsRectItem

    class Both(QObject, QGraphicsRectItem):
      """An object with two halves."""

    both = Both()
    both.setRect(1.0, 2.0, 3.0, 4.0)
    address = both.uglySide.call(RECT)
    self.assertEqual(
        QRectF._cuteOwning(address), QRectF(1.0, 2.0, 3.0, 4.0))
