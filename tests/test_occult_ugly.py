"""
TestOccultUgly tests 'Ugly', which stands for one C++ object on behalf
of its cute side.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import gc
import sys
import weakref
from typing import TYPE_CHECKING
from unittest import mock

from worktoy.waitaminute import MissingVariable, TypeException
from worktoy.work_test import BaseTest

from cutienator.occult import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict

#  Addresses no real object has, one for each test that needs one.
_FAKE = 0x7ead0000


class _CuteSide:
  """A stand-in for a cute object, which an 'Ugly' only refers to."""


class TestOccultUgly(BaseTest):
  """
  Tests 'Ugly': its address and how it is found by it, its part, its
  cute side, owning and watching the C++ object, and calling a ritual
  on it.

  What to know before adding a test
  ---------------------------------

  - Most tests replace 'Rituals.callFrom' for their own length, and use
    made-up addresses ('_address'), so each sees the ritual an 'Ugly'
    would run, and the part it is run from, and nothing is run.
  - One test watches a real QObject made and removed by the rituals of
    QtCore, so it needs the target file of QtCore built, as every test
    of a cute class does.
  - An 'Ugly' removes its object, or its watcher, when it is collected.
    A test of that drops the last reference and collects.
  """

  __count__ = 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  HELPERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _address(cls) -> int:
    """A made-up address, another for each call."""
    cls.__count__ += 1
    return _FAKE + 16 * cls.__count__

  def _calls(self) -> Any:
    """Replaces 'Rituals.callFrom' for the test, and gives the
    stand-in."""
    callFrom = mock.patch.object(Rituals, 'callFrom').start()
    self.addCleanup(mock.patch.stopall)
    return callFrom

  def _ugly(self) -> Ugly:
    """An 'Ugly' of a made-up address."""
    ugly = Ugly()
    ugly.setAddress(self._address())
    return ugly

  def _owned(self, ritualName: str) -> Ugly:
    """An 'Ugly' of a made-up address in QtCore that owns its object,
    removed by 'ritualName'."""
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    ugly.setDeleteRitual(ritualName)
    return ugly

  @staticmethod
  def _removed(callFrom: Any) -> list:
    """The name of each ritual the stand-in of 'Rituals.callFrom' was
    asked to run, in order."""
    return [call[0][1] for call in callFrom.call_args_list]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE ADDRESS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_address(self) -> None:
    """The address is set once, and found back by it."""
    ugly = Ugly()
    address = self._address()
    ugly.setAddress(address)
    self.assertEqual(ugly.getAddress(), address)
    self.assertIs(Ugly.at(address), ugly)

  def test_no_address_yet(self) -> None:
    """Before an address is set, asking for it raises."""
    with self.assertRaises(MissingVariable):
      Ugly().getAddress()

  def test_an_address_must_be_a_positive_int(self) -> None:
    """An address that is no 'int', or a 'bool', is refused, and so is
    one below one."""
    for address in ('0x10', 1.0, True, None):
      with self.subTest(address=address):
        with self.assertRaises(TypeException):
          Ugly().setAddress(address)
    for address in (0, -16):
      with self.subTest(address=address):
        with self.assertRaises(ValueError):
          Ugly().setAddress(address)

  def test_an_address_is_set_once(self) -> None:
    """An 'Ugly' does not move to another object, naming both."""
    ugly = self._ugly()
    other = self._address()
    with self.assertRaises(RuntimeError) as caught:
      ugly.setAddress(other)
    self.assertIn(hex(ugly.getAddress()), str(caught.exception))
    self.assertIn(hex(other), str(caught.exception))

  def test_an_inner_address(self) -> None:
    """The address of an object inside another is set once, as any,
    and refused as any, but 'Ugly.at' does not find it by it: there the
    object it lives in stands."""
    holder = self._ugly()
    address = holder.getAddress()
    inner = Ugly()
    inner.setInnerAddress(address)
    self.assertEqual(inner.getAddress(), address)
    self.assertIs(Ugly.at(address), holder)
    with self.assertRaises(RuntimeError):
      inner.setInnerAddress(self._address())
    for wrong in ('0x10', True):
      with self.subTest(address=wrong):
        with self.assertRaises(TypeException):
          Ugly().setInnerAddress(wrong)
    with self.assertRaises(ValueError):
      Ugly().setInnerAddress(0)

  def test_an_address_of_no_ugly(self) -> None:
    """Looking up an address no 'Ugly' stands for raises, naming it."""
    address = self._address()
    with self.assertRaises(LookupError) as caught:
      Ugly.at(address)
    self.assertIn(hex(address), str(caught.exception))

  def test_an_ugly_collected_is_found_no_more(self) -> None:
    """Once its 'Ugly' is collected, its address finds nothing."""
    ugly = self._ugly()
    address = ugly.getAddress()
    del ugly
    gc.collect()
    with self.assertRaises(LookupError):
      Ugly.at(address)

  def test_more_addresses_of_one_object(self) -> None:
    """An object known by more addresses, as one of several bases, is
    found by each."""
    ugly = self._ugly()
    other = self._address()
    ugly.addPartAddress(other)
    self.assertIs(Ugly.at(other), ugly)
    self.assertNotEqual(ugly.getAddress(), other)

  def test_more_addresses_refused(self) -> None:
    """Another address must be a positive 'int', after the first."""
    for address in ('x', False):
      with self.subTest(address=address):
        with self.assertRaises(TypeException):
          self._ugly().addPartAddress(address)
    with self.assertRaises(ValueError):
      self._ugly().addPartAddress(0)
    with self.assertRaises(MissingVariable):
      Ugly().addPartAddress(self._address())

  def test_str_and_repr(self) -> None:
    """'str' and 'repr' say where the object is, or that it is not yet
    known."""
    self.assertEqual(str(Ugly()), '<Ugly with no address yet>')
    ugly = self._ugly()
    said = '<Ugly of the C++ object at %s>' % hex(ugly.getAddress())
    self.assertEqual(str(ugly), said)
    self.assertEqual(repr(ugly), said)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  THE PART AND THE CUTE SIDE   # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_the_part(self) -> None:
    """No part until set; a part is a 'str', set once."""
    ugly = self._ugly()
    self.assertIsNone(ugly.getPartName())
    ugly.setPartName('QtGraphs')
    self.assertEqual(ugly.getPartName(), 'QtGraphs')
    with self.assertRaises(TypeException):
      self._ugly().setPartName(7)
    with self.assertRaises(RuntimeError) as caught:
      ugly.setPartName('QtCharts')
    self.assertIn("given after 'QtGraphs'", str(caught.exception))

  def test_the_part_is_set_once(self) -> None:
    """A second part is refused, saying so."""
    self._calls()
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    ugly.setDeleteRitual('ritual_drop')
    with self.assertRaises(RuntimeError) as caught:
      ugly.setPartName('QtGraphs')
    self.assertIn("is set once: 'QtGraphs' was given after 'QtCore'",
                  str(caught.exception))

  def test_the_cute_side(self) -> None:
    """The cute side is kept without keeping it alive; once it is gone,
    asking for it raises."""
    ugly = self._ugly()
    with self.assertRaises(MissingVariable):
      ugly.getCuteSide()
    cute = _CuteSide()
    ugly.setCuteSide(cute)
    self.assertIs(ugly.getCuteSide(), cute)
    del cute
    gc.collect()
    with self.assertRaises(RuntimeError) as caught:
      ugly.getCuteSide()
    self.assertIn('no longer exists', str(caught.exception))

  def test_ours(self) -> None:
    """An object is no object of a class of ours until said."""
    ugly = self._ugly()
    self.assertIs(ugly.isOurs(), False)
    ugly.setOurs()
    self.assertIs(ugly.isOurs(), True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OWNING   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_object_owned_is_removed_when_collected(self) -> None:
    """An object Python owns is removed by its delete ritual, run from
    its part, once its 'Ugly' is collected, and not before."""
    callFrom = self._calls()
    ugly = self._ugly()
    address = ugly.getAddress()
    ugly.setPartName('QtGraphs')
    self.assertIs(ugly.isOwned(), False)
    self.assertIsNone(ugly.getDeleteRitual())
    ugly.setDeleteRitual('ritual_drop_QBarSeries')
    self.assertIs(ugly.isOwned(), True)
    self.assertEqual(ugly.getDeleteRitual(), 'ritual_drop_QBarSeries')
    callFrom.assert_not_called()
    del ugly
    gc.collect()
    callFrom.assert_called_once_with(
        'QtGraphs', 'ritual_drop_QBarSeries', address)

  def test_an_object_disowned_is_not_removed(self) -> None:
    """An object disowned is left to Qt; disowning one never owned is
    nothing."""
    call = self._calls()
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    ugly.disown()
    ugly.setDeleteRitual('ritual_ZN6QCutieD1Ev')
    ugly.disown()
    self.assertIs(ugly.isOwned(), False)
    del ugly
    gc.collect()
    call.assert_not_called()

  def test_the_delete_ritual_refused(self) -> None:
    """A delete ritual that is no 'str', one with no address or no part,
    and a second one, are refused."""
    self._calls()
    with self.assertRaises(TypeException):
      self._ugly().setDeleteRitual(None)
    with self.assertRaises(MissingVariable):
      Ugly().setDeleteRitual('ritual_drop')
    with self.assertRaises(MissingVariable) as caught:
      self._ugly().setDeleteRitual('ritual_drop')
    self.assertIn('__part_name__', str(caught.exception))
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    ugly.setDeleteRitual('ritual_drop')
    ugly.disown()
    with self.assertRaises(RuntimeError) as caught:
      ugly.setDeleteRitual('ritual_drop')
    self.assertIn('set once', str(caught.exception))

  def test_an_object_taken_back_is_removed(self) -> None:
    """An object disowned and taken back is Python's again, removed once
    when its Ugly goes; so is one never owned; taking back one Python
    owns changes nothing; disowned again, it is left to Qt."""
    call = self._calls()
    ugly = self._owned('ritual_ZN6QCutieD1Ev')
    address = ugly.getAddress()
    ugly.disown()
    ugly.takeBack('ritual_ZN6QCutieD1Ev')
    self.assertIs(ugly.isOwned(), True)
    ugly.takeBack('ritual_other')
    self.assertEqual(ugly.getDeleteRitual(), 'ritual_ZN6QCutieD1Ev')
    del ugly
    gc.collect()
    call.assert_called_once_with(
        'QtCore', 'ritual_ZN6QCutieD1Ev', address)
    call.reset_mock()
    fresh = self._ugly()
    fresh.setPartName('QtCore')
    fresh.takeBack('ritual_ZN6QCutieD1Ev')
    self.assertIs(fresh.isOwned(), True)
    fresh.disown()
    self.assertIs(fresh.isOwned(), False)
    fresh.takeBack('ritual_ZN6QCutieD1Ev')
    fresh.disown()
    del fresh
    gc.collect()
    call.assert_not_called()

  def test_taking_back_refused(self) -> None:
    """A ritual that is no text, an Ugly with no part, and a QObject Qt
    watches are refused."""
    self._calls()
    with self.assertRaises(TypeException):
      self._ugly().takeBack(None)
    with self.assertRaises(MissingVariable):
      self._ugly().takeBack('ritual_drop')
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    with mock.patch.object(Ugly, 'isWatched', return_value=True):
      with self.assertRaises(RuntimeError) as caught:
        ugly.takeBack('ritual_drop')
    self.assertIn('Qt watches', str(caught.exception))
    self.assertIs(ugly.isOwned(), False)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STANDING ON ANOTHER  # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_object_standing_on_another_goes_first(self) -> None:
    """Of an object and the two standing on it, the object is removed
    last, whichever 'Ugly' goes first, and each just once."""
    callFrom = self._calls()
    names = ('under', 'over', 'beside')
    for order in (names, names[::-1], ('over', 'under', 'beside')):
      with self.subTest(order=order):
        callFrom.reset_mock()
        uglies = {name: self._owned('ritual_drop_' + name)
                  for name in names}
        uglies['over'].standOn(uglies['under'])
        uglies['beside'].standOn(uglies['under'])
        for name in order:
          del uglies[name]
          gc.collect()
          if uglies.keys() & {'over', 'beside'}:
            self.assertNotIn('ritual_drop_under', self._removed(callFrom))
        removed = self._removed(callFrom)
        self.assertEqual(sorted(removed),
                         sorted('ritual_drop_' + name for name in names))
        self.assertEqual(removed[-1], 'ritual_drop_under')

  def test_standing_on_another_in_one_round_of_the_collector(self) -> None:
    """Two 'Ugly' objects in a cycle, which the collector takes in one
    round, in an order of its own: the one stood on is removed last,
    both ways round, and a copy standing on the same is removed first
    too."""
    callFrom = self._calls()
    for first in ('under', 'over'):
      with self.subTest(first=first):
        callFrom.reset_mock()
        made = [self._owned('ritual_drop_' + first)]
        made.append(self._owned('ritual_drop_' + (
            'over' if first == 'under' else 'under')))
        under, over = made if first == 'under' else made[::-1]
        copy = self._owned('ritual_drop_copy')
        over.standOn(under)
        copy.standOn(under)
        under.cycle, over.cycle, copy.cycle = over, copy, under
        del made, under, over, copy
        gc.collect()
        removed = self._removed(callFrom)
        self.assertEqual(sorted(removed), [
            'ritual_drop_copy', 'ritual_drop_over', 'ritual_drop_under'])
        self.assertEqual(removed[-1], 'ritual_drop_under')

  def test_standing_on_another_disowned(self) -> None:
    """An object disowned that stands on another keeps it from Python's
    removal for good, as Qt may keep the first; one stood on that is
    disowned is never removed by Python."""
    callFrom = self._calls()
    under = self._owned('ritual_drop_under')
    over = self._owned('ritual_drop_over')
    over.standOn(under)
    over.disown()
    del under, over
    gc.collect()
    callFrom.assert_not_called()
    under = self._owned('ritual_drop_under')
    over = self._owned('ritual_drop_over')
    over.standOn(under)
    under.disown()
    del under, over
    gc.collect()
    self.assertEqual(self._removed(callFrom), ['ritual_drop_over'])

  def test_standing_on_another_not_owned(self) -> None:
    """Standing on an object Python does not own holds nothing back."""
    callFrom = self._calls()
    under = self._ugly()
    over = self._owned('ritual_drop_over')
    over.standOn(under)
    del over
    gc.collect()
    self.assertEqual(self._removed(callFrom), ['ritual_drop_over'])

  def test_standing_on_another_refused(self) -> None:
    """Only an 'Ugly' is stood on, never itself, and only by an object
    Python owns, also not after 'disown'."""
    self._calls()
    over = self._owned('ritual_drop_over')
    with self.assertRaises(TypeException):
      over.standOn(over.getAddress())
    with self.assertRaises(ValueError) as caught:
      over.standOn(over)
    self.assertIn(hex(over.getAddress()), str(caught.exception))
    plain = self._ugly()
    with self.assertRaises(RuntimeError) as caught:
      plain.standOn(over)
    self.assertIn("not Python's own", str(caught.exception))
    over.disown()
    with self.assertRaises(RuntimeError):
      over.standOn(self._owned('ritual_drop_under'))

  def test_a_delete_ritual_that_raises(self) -> None:
    """A delete ritual that raises, as one not built here, still lets go
    of what the object stood on, which is removed, and its error is
    raised then; a second error is raised in its place, with the first
    as its context."""
    callFrom = self._calls()
    failing = dict()  # type: Dict[str, BaseException]

    def run(partName: str, name: str, *args: Any) -> None:
      """Raises for the rituals in 'failing'."""
      if name in failing:
        raise failing[name]

    callFrom.side_effect = run
    failing['ritual_drop_over'] = NotImplementedError('not built here')
    under = self._owned('ritual_drop_under')
    over = self._owned('ritual_drop_over')
    over.standOn(under)
    del under
    gc.collect()
    self.assertEqual(self._removed(callFrom), [])
    with self.assertRaises(NotImplementedError):
      over.__delete_watch__()
    self.assertEqual(self._removed(callFrom),
                     ['ritual_drop_over', 'ritual_drop_under'])
    callFrom.reset_mock()
    failing['ritual_drop_over'] = ValueError('first')
    failing['ritual_drop_under'] = NotImplementedError('second')
    under = self._owned('ritual_drop_under')
    over = self._owned('ritual_drop_over')
    beside = self._owned('ritual_drop_beside')
    over.standOn(under)
    over.standOn(beside)
    del under, beside
    gc.collect()
    with self.assertRaises(NotImplementedError) as caught:
      over.__delete_watch__()
    self.assertIsInstance(caught.exception.__context__, ValueError)
    self.assertEqual(sorted(self._removed(callFrom)), [
        'ritual_drop_beside', 'ritual_drop_over', 'ritual_drop_under'])

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  EMPTIED  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_object_emptied(self) -> None:
    """An object C++ moved from runs no ritual and is handed nowhere,
    each refusal naming it and the reason; Python's removal of it still
    runs when its 'Ugly' goes, and 'deleteLater' never does."""
    callFrom = self._calls()
    ugly = self._owned('ritual_drop_moved')
    address = ugly.getAddress()
    cuteSide = _CuteSide()
    ugly.setCuteSide(cuteSide)
    self.assertIs(ugly.isEmptied(), False)
    ugly.setEmptied("it was moved from by 'QMoved(other)'")
    self.assertIs(ugly.isEmptied(), True)
    for refused in (lambda: ugly.call('ritual_size', 3), ugly.getAddress,
                    ugly.disown, ugly.watch):
      with self.subTest(refused=refused):
        with self.assertRaises(RuntimeError) as caught:
          refused()
        said = str(caught.exception)
        self.assertIn(hex(address), said)
        self.assertIn('_CuteSide', said)
        self.assertIn("moved from by 'QMoved(other)'", said)
    ugly.letGo()
    callFrom.assert_not_called()
    self.assertIs(ugly.isOwned(), True)
    #  The last refusal and its traceback hold the 'Ugly' too.
    del ugly, refused, caught
    gc.collect()
    callFrom.assert_called_once_with('QtCore', 'ritual_drop_moved', address)

  def test_an_object_emptied_refused(self) -> None:
    """A reason that is no text, an 'Ugly' of no address, and a second
    emptying, naming both reasons, are refused."""
    self._calls()
    with self.assertRaises(TypeException):
      self._ugly().setEmptied(None)
    with self.assertRaises(MissingVariable):
      Ugly().setEmptied('moved from')
    ugly = self._ugly()
    ugly.setEmptied('moved from once')
    with self.assertRaises(RuntimeError) as caught:
      ugly.setEmptied('moved from twice')
    self.assertIn('moved from once', str(caught.exception))
    self.assertIn('moved from twice', str(caught.exception))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  WATCHING   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_an_object_not_watched_is_never_gone(self) -> None:
    """An object not watched is never said to be gone, and Qt is not
    asked."""
    call = self._calls()
    ugly = self._ugly()
    self.assertIs(ugly.isWatched(), False)
    self.assertIs(ugly.isGone(), False)
    call.assert_not_called()

  def test_watching_an_object(self) -> None:
    """Qt is asked to watch the object, once; whether it is gone is
    asked of the watcher; the watcher is removed when the 'Ugly' is
    collected."""
    call = self._calls()
    watcher = self._address()
    call.return_value = watcher
    ugly = self._ugly()
    address = ugly.getAddress()
    ugly.watch()
    call.assert_called_once_with(
        'QtCore', Ugly.__watch_make_ritual__, address)
    self.assertIs(ugly.isWatched(), True)
    call.return_value = False
    with self.assertRaises(RuntimeError) as caught:
      ugly.watch()
    self.assertIn('already watches', str(caught.exception))
    call.reset_mock()
    self.assertIs(ugly.isGone(), False)
    call.assert_called_once_with(
        'QtCore', Ugly.__watch_ask_ritual__, watcher)
    call.reset_mock()
    del ugly
    gc.collect()
    call.assert_called_once_with(
        'QtCore', Ugly.__watch_drop_ritual__, watcher)

  def test_an_object_qt_removed(self) -> None:
    """Once Qt has removed it, its address is refused, and so is a
    lookup by it."""
    call = self._calls()
    call.return_value = self._address()
    ugly = self._ugly()
    address = ugly.getAddress()
    ugly.watch()
    call.return_value = True
    with self.assertRaises(RuntimeError) as caught:
      ugly.getAddress()
    self.assertIn('Qt has removed the C++ object', str(caught.exception))
    with self.assertRaises(LookupError) as caught:
      Ugly.at(address)
    self.assertIn('another object', str(caught.exception))

  def test_a_watched_object_qt_holds_is_kept(self) -> None:
    """Handed to Qt, a watched object keeps its cute side alive until Qt
    removes it, and a second keeping does nothing; one not watched is
    not kept."""
    call, gone = self._calls(), []
    answers = {Ugly.__watch_make_ritual__: self._address(),
               Ugly.__watch_ask_ritual__: False}
    call.side_effect = lambda partName, name, *args: (
        gone.pop() if gone and name == Ugly.__next_gone_ritual__
        else answers.get(name))
    with mock.patch.object(Ugly, '__kept_uglies__', dict()) as kept:
      plain, side = self._ugly(), _CuteSide()
      plain.setCuteSide(side)
      plain.disown()
      self.assertIs(plain.isKept(), False)
      ugly, cute = self._ugly(), _CuteSide()
      ugly.watch()
      ugly.setCuteSide(cute)
      held = weakref.ref(cute)
      ugly.disown()
      self.assertIs(ugly.isKept(), True)
      self.assertIs(kept[ugly.getAddress()], ugly)
      ugly.keepCuteSide()
      self.assertEqual(len(kept), 1)
      del cute
      gc.collect()
      self.assertIsNotNone(held())
      gone.append(ugly.getAddress())
      answers[Ugly.__watch_ask_ritual__] = True
      Ugly.releaseGone()
      self.assertIs(ugly.isKept(), False)
      self.assertEqual(kept, {})
      gc.collect()
      self.assertIsNone(held())

  def test_whether_an_object_has_a_parent(self) -> None:
    """Qt is asked for the parent of the object at its address."""
    call = self._calls()
    ugly = self._ugly()
    call.return_value = 0
    self.assertIs(ugly.hasParent(), False)
    call.assert_called_with(
        'QtCore', Ugly.__parent_ritual__, ugly.getAddress())
    call.return_value = self._address()
    self.assertIs(ugly.hasParent(), True)

  def test_letting_go_of_an_object_python_alone_held(self) -> None:
    """Python's letting go removes the object by 'deleteLater', unless
    Python ends, Qt removed it already, or it has a parent."""
    call = self._calls()
    answers = {Ugly.__watch_make_ritual__: self._address(),
               Ugly.__watch_ask_ritual__: False,
               Ugly.__remove_ritual__: True}
    call.side_effect = lambda partName, name, *args: answers.get(name)
    ugly = self._ugly()
    ugly.watch()
    watcher = answers[Ugly.__watch_make_ritual__]

    def removed() -> bool:
      """Says whether 'deleteLater' was asked for."""
      return any(one.args[1] == Ugly.__remove_ritual__
                 for one in call.call_args_list)

    with mock.patch.object(sys, 'is_finalizing', return_value=True):
      ugly.letGo()
    self.assertIs(removed(), False)
    ugly.letGo()
    call.assert_called_with('QtCore', Ugly.__remove_ritual__, watcher)

  def test_letting_go_takes_back_what_was_handed_over(self) -> None:
    """Each function of Python noted as handed to C++ is taken back, in
    the order it was noted, before the removal is asked for, and once;
    an object that has a parent after all keeps them."""
    call = self._calls()
    answers = {Ugly.__watch_make_ritual__: self._address(),
               Ugly.__watch_ask_ritual__: False,
               Ugly.__take_back_ritual__: False}
    call.side_effect = lambda partName, name, *args: answers.get(name)
    ugly = self._ugly()
    ugly.watch()
    address = ugly.getAddress()
    ugly.noteTaken('QtWidgets', 'ritual_take', b'event')
    ugly.noteTaken('QtWidgets', 'ritual_take', b'paintEvent')
    watcher = answers[Ugly.__watch_make_ritual__]
    taken = [mock.call('QtCore', Ugly.__take_back_ritual__, watcher, 77,
                       address, key) for key in (b'event', b'paintEvent')]
    removes = mock.call('QtCore', Ugly.__remove_ritual__, watcher)
    with mock.patch.object(Rituals, 'findAddress', return_value=77) as find:
      ugly.letGo()
      self.assertEqual(call.call_args_list[-1:], taken[:1])
      self.assertNotIn(removes, call.call_args_list)
      answers[Ugly.__take_back_ritual__] = True
      call.reset_mock()
      ugly.letGo()
      self.assertEqual(call.call_args_list, [*taken, removes])
      find.assert_called_with('QtWidgets', 'ritual_take')
      call.reset_mock()
      ugly.letGo()
      self.assertEqual(call.call_args_list, [removes])

  def test_watching_needs_an_address(self) -> None:
    """Watching an object of no address raises."""
    self._calls()
    with self.assertRaises(MissingVariable):
      Ugly().watch()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CALLING  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def test_calling_a_ritual_on_the_object(self) -> None:
    """A ritual is run on the address, with what is handed after it,
    from the part set; with no part set, no ritual is run."""
    callFrom = self._calls()
    callFrom.return_value = 'from callFrom'
    ugly = self._ugly()
    address = ugly.getAddress()
    with self.assertRaises(MissingVariable) as caught:
      ugly.call('ritual_size', 3)
    self.assertIn('__part_name__', str(caught.exception))
    callFrom.assert_not_called()
    ugly.setPartName('QtGraphs')
    self.assertEqual(ugly.call('ritual_size', 4), 'from callFrom')
    callFrom.assert_called_once_with('QtGraphs', 'ritual_size', address, 4)

  def test_calling_a_ritual_no_sigil_file_lists(self) -> None:
    """A ritual no sigil file lists raises NotImplementedError naming
    it, as 'call' says, before anything runs on the made-up address."""
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    with self.assertRaises(NotImplementedError) as caught:
      ugly.call('ritual_cutie_listed_nowhere', 3)
    self.assertIn("'ritual_cutie_listed_nowhere'", str(caught.exception))

  def test_calling_a_ritual_with_a_number_too_wide(self) -> None:
    """A whole number wider than the place the ritual takes it in raises
    OverflowError, as 'call' says, before anything runs: here an 'int'
    of QObject's 'startTimer' handed 2 ** 32 + 7, of which 'ctypes'
    would hand Qt 7."""
    ugly = self._ugly()
    ugly.setPartName('QtCore')
    name = 'ritual_ZN7QObject10startTimerEiN2Qt9TimerTypeE'
    self.assertEqual(Rituals.getSigils('QtCore')[name][2], 'int')
    with self.assertRaises(OverflowError) as caught:
      ugly.call(name, 2 ** 32 + 7, 1)
    self.assertIn('handed %d' % (2 ** 32 + 7), str(caught.exception))

  def test_a_real_qobject_watched_and_removed(self) -> None:
    """A QObject made by its ritual, watched, then removed by its
    destructor: the 'Ugly' sees it is gone."""
    address = Rituals.callFrom('QtCore', 'ritual_ZN7QObjectC1EPS_', None)
    ugly = Ugly()
    ugly.setAddress(address)
    ugly.watch()
    self.assertIs(ugly.isGone(), False)
    self.assertEqual(ugly.getAddress(), address)
    Rituals.callFrom('QtCore', 'ritual_ZN7QObjectD1Ev', address)
    self.assertIs(ugly.isGone(), True)
    with self.assertRaises(RuntimeError):
      ugly.getAddress()
