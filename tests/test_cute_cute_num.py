"""
TestCuteCuteNum tests 'CuteNum', the one base of every enum of Qt that
is no flags enum.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import pickle
from decimal import Decimal
from fractions import Fraction
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.mcls import BaseObject
from worktoy.work_test import BaseTest

from cutienator.cute import CuteFlags, CuteJoin, CuteNum, DoorNumber

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class _Direction(CuteNum):
  """An enum of module level, so that 'pickle' finds it."""
  Forward = Kee[int](0)
  Backward = Kee[int](1)


class _Rotation(CuteNum):
  """A second enum with a member of the number of one of '_Direction'."""
  Clockwise = Kee[int](1)


class _Option(CuteFlags):
  """Flags with a value of the number of one of '_Direction'."""
  Wide = 0x1


class _Arrow(BaseObject):
  """A class with signatures, as every cute class is. Its '==' takes a
  member of '_Direction', as that of a QPen takes one of 'Qt.PenStyle',
  and tells Python of anything else that it has no answer, as every
  cute class does."""

  @overload(_Direction)
  def __eq__(self, direction: _Direction) -> bool:
    return True if direction is _Direction.Backward else False

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    return NotImplemented


class TestCuteCuteNum(BaseTest):
  """
  Tests 'CuteNum': a member is itself among members and flags, its
  number among numbers, adds as its number, is stored and read back as
  itself, and what a signature naming the enum takes in its place.
  """

  def test_a_member_is_itself(self) -> None:
    """Among members and flags, a member is equal to itself alone."""
    self.assertEqual(_Direction.Backward, _Direction.Backward)
    self.assertNotEqual(_Direction.Backward, _Direction.Forward)
    self.assertNotEqual(_Direction.Backward, _Rotation.Clockwise)
    self.assertNotEqual(_Direction.Backward, _Option.Wide)

  def test_a_member_is_its_number(self) -> None:
    """Among numbers, a member is equal to its number, but never to a
    'bool', and hashes as its number."""
    self.assertEqual(_Direction.Backward, 1)
    self.assertNotEqual(_Direction.Backward, 2)
    self.assertNotEqual(_Direction.Backward, True)
    self.assertNotEqual(_Direction.Forward, False)
    self.assertEqual(hash(_Direction.Backward), hash(1))
    self.assertIn(1, {_Direction.Backward})
    #  As its number answers, whatever kind of number it is asked about,
    #  and on either side.
    for one in (1, 1.0, Fraction(1), Decimal(1), DoorNumber(1)):
      with self.subTest(one=one):
        self.assertTrue(_Direction.Backward == one)
        self.assertTrue(one == _Direction.Backward)
        self.assertFalse(_Direction.Forward == one)
    self.assertNotEqual(_Direction.Backward, 'Backward')
    self.assertNotEqual(_Direction.Backward, None)

  def test_an_object_with_signatures_is_asked_itself(self) -> None:
    """An object of a class with signatures, as a cute object, is asked
    itself, with the member and not with its number: on either side of
    '==' it answers for the members it takes, and a member of another
    enum, a value of flags or a join of the same number is not equal
    to it."""
    arrow = _Arrow()
    self.assertIs(_Direction.Backward.__eq__(arrow), NotImplemented)
    self.assertTrue(arrow == _Direction.Backward)
    self.assertTrue(_Direction.Backward == arrow)
    self.assertFalse(arrow == _Direction.Forward)
    self.assertFalse(_Direction.Forward == arrow)
    self.assertFalse(_Direction.Backward != arrow)
    self.assertTrue(_Direction.Forward != arrow)
    #  The number 1 of another enum is no 'Backward' on the way.
    self.assertEqual(_Rotation.Clockwise.value, _Direction.Backward.value)
    self.assertFalse(arrow == _Rotation.Clockwise)
    self.assertFalse(_Rotation.Clockwise == arrow)
    self.assertTrue(_Rotation.Clockwise != arrow)

  def test_bits_of_members_and_values(self) -> None:
    """'|', '&' and '^' of a member with a member of any enum, or a
    value of flags, give a join, never a plain number."""
    for other in (_Direction.Backward, _Rotation.Clockwise, _Option.Wide):
      with self.subTest(other=other):
        for given in (_Direction.Forward | other,
                      _Direction.Backward & other,
                      _Direction.Backward ^ other):
          self.assertIs(type(given), CuteJoin)
        self.assertEqual((_Direction.Forward | other).value, 1)
        self.assertEqual((_Direction.Backward & other).value, 1)
        self.assertEqual((_Direction.Backward ^ other).value, 0)

  def test_three_members_join(self) -> None:
    """A join joins on with a member, either side, as 'A | B | C'."""
    joined = _Direction.Backward | _Rotation.Clockwise | _Direction.Forward
    self.assertIs(type(joined), CuteJoin)
    self.assertEqual(joined.value, 1)
    self.assertIs(type(_Option.Wide | (_Direction.Backward | _Direction
                                       .Forward)), CuteJoin)

  def test_bits_with_a_bare_number(self) -> None:
    """Bits of a member with a bare number are refused."""
    for operate in (lambda a, b: a | b, lambda a, b: a & b,
                    lambda a, b: a ^ b):
      with self.assertRaises(TypeError):
        operate(_Direction.Backward, 1)

  def test_a_member_adds_as_its_number(self) -> None:
    """A member plus a number, either way round, is a plain number."""
    self.assertEqual(_Direction.Backward + 2, 3)
    self.assertEqual(2 + _Direction.Backward, 3)

  def test_a_member_is_stored_and_read_back(self) -> None:
    """A member, named or not, comes back from 'pickle' as itself."""
    for member in (_Direction.Backward, _Direction(7)):
      with self.subTest(member=member):
        self.assertIs(pickle.loads(pickle.dumps(member)), member)

  def test_one_member_when_two_threads_make_it(self) -> None:
    """Where a second thread asks for a new number between the first
    thread's look in the record and its storing there, both are given
    the member stored first: one number is still one member, owned by
    its enum once."""

    class _Race(CuteNum):
      """An enum whose record of nameless members is swapped below."""
      Only = Kee[int](1)

    class Missed(dict):
      """A record in which each look misses, as the look of a thread
      does that runs before another stores the member."""

      def __getitem__(self, number: int) -> Any:
        raise KeyError(number)

    type.__setattr__(_Race, '__nameless_members__',
                     Missed(_Race.__nameless_members__))
    first = _Race(40)
    self.assertIs(_Race(40), first)
    self.assertIs(_Race[40], first)
    self.assertTrue(_Race.isNameless(first))
    self.assertEqual(first.value, 40)
    self.assertEqual(first.owners, (_Race,))
    self.assertEqual(list(_Race), [_Race.Only])
    self.assertIs(_Race(1), _Race.Only)

  def test_what_a_signature_takes_in_place_of_a_member(self) -> None:
    """A number of a member, or its name, is taken as the member; a door
    number, and a number of no member, are not."""
    self.assertIs(_Direction.__cast_as__(1), _Direction.Backward)
    self.assertIs(_Direction.__cast_as__('Forward'), _Direction.Forward)
    self.assertIs(
        _Direction.__cast_as__(DoorNumber(1)), NotImplemented)
    self.assertIs(_Direction.__cast_as__(9), NotImplemented)

  def test_a_high_number_given_as_a_signed_one(self) -> None:
    """A number no signed 'int' of C++ holds comes back from one below 0:
    the member is found all the same (2026-12-26, the ledger's P368). One
    that no member has stays as it is."""

    class High(CuteNum):
      """Has the highest number of 32 bits."""

      Low = Kee[int](1)
      Last = Kee[int](0xffffffff)

    self.assertIs(High(-1), High.Last)
    self.assertIs(High(0xffffffff), High.Last)
    self.assertEqual(High(-5).value, -5)
