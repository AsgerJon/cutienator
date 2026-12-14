"""
TestCuteCuteJoin tests 'CuteJoin', what members of enums and values of
flags of different kinds give, joined.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.keenum import Kee
from worktoy.mcls import BaseObject
from worktoy.work_test import BaseTest

from cutienator.cute import CuteFlags, CuteJoin, CuteNum


class _Text(CuteNum):
  """An enum whose members are joined as bits, as Qt's TextFlag."""
  Wrap = Kee[int](0x1000)
  Tabs = Kee[int](0x400)


class _Align(CuteFlags):
  """Flags joined with the members of '_Text', as Qt's AlignmentFlag."""
  Left = 0x1
  Top = 0x20


class _Taker(BaseObject):
  """A class with signatures, as every cute class is. Its '==' takes a
  member of '_Text', and tells Python of anything else that it has no
  answer, as every cute class does."""

  @overload(_Text)
  def __eq__(self, text: _Text) -> bool:
    return True if text is _Text.Wrap else False

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    return NotImplemented


class TestCuteCuteJoin(BaseTest):
  """
  Tests 'CuteJoin': a join of three and more, either side, its number,
  its refusal of a bare number, equality, truth and its text.
  """

  def test_a_join_of_three(self) -> None:
    """'A | B | C' of members and flags of different kinds is a join of
    every bit."""
    joined = _Align.Left | _Text.Wrap | _Text.Tabs
    self.assertIs(type(joined), CuteJoin)
    self.assertEqual(joined.value, 0x1401)
    self.assertEqual(int(joined), 0x1401)
    self.assertEqual((_Text.Wrap | _Text.Tabs | _Align.Left).value, 0x1401)
    self.assertEqual((_Text.Wrap | (_Align.Left | _Align.Top)).value,
                     0x1021)

  def test_bits_of_a_join(self) -> None:
    """'&' and '^' with a join give a join, shown by its number."""
    joined = _Align.Left | _Text.Wrap
    self.assertEqual((joined & _Text.Wrap).value, 0x1000)
    self.assertEqual((_Text.Wrap ^ joined).value, 0x1)
    self.assertEqual(repr(joined & _Text.Wrap), '<CuteJoin>.0x1000')

  def test_a_bare_number_is_refused(self) -> None:
    """A join and a bare number, or a 'bool', either side, are
    refused."""
    joined = _Align.Left | _Text.Wrap
    for other in (4, True):
      for operate in (lambda a, b: a | b, lambda a, b: b | a,
                      lambda a, b: a & b, lambda a, b: b & a,
                      lambda a, b: a ^ b, lambda a, b: b ^ a):
        with self.assertRaises(TypeError):
          operate(joined, other)
    with self.assertRaises(TypeError):
      CuteJoin(True)
    with self.assertRaises(TypeError):
      CuteJoin('1')

  def test_equal_truth_and_hash(self) -> None:
    """Joins of one number are equal; against anything else a join
    answers as its number; a 'bool' is no number of it."""
    first = _Align.Left | _Text.Wrap
    second = _Text.Wrap | _Align.Left
    self.assertEqual(first, second)
    self.assertEqual(hash(first), hash(second))
    self.assertEqual(first, 0x1001)
    self.assertNotEqual(CuteJoin(1), True)
    self.assertEqual(CuteJoin(0x1000), _Text.Wrap)
    self.assertTrue(first)
    self.assertFalse(_Text.Wrap & _Align.Left)
    self.assertTrue(0x1001 == first)
    self.assertTrue(first == 4097.0)

  def test_an_object_with_signatures_is_asked_itself(self) -> None:
    """An object of a class with signatures, as a cute object, is asked
    itself, with the join and not with its number: a join of the number
    of a member is not that member on the way."""
    taker = _Taker()
    self.assertTrue(taker == _Text.Wrap)
    wrap = _Text.Wrap | _Text.Wrap
    self.assertEqual(wrap.value, _Text.Wrap.value)
    self.assertIs(wrap.__eq__(taker), NotImplemented)
    self.assertFalse(wrap == taker)
    self.assertFalse(taker == wrap)
    self.assertTrue(wrap != taker)

  def test_its_text_names_what_was_joined(self) -> None:
    """The text of a join by '|' names its parts in order."""
    joined = _Align.Left | _Align.Top | _Text.Wrap
    self.assertEqual(repr(joined), '<CuteJoin>.Left|Top|Wrap')

  def test_its_text_names_every_bit(self) -> None:
    """A part made by '&' or '^', joined on by '|', is named by its
    number, so the text names every bit; one of no bits adds
    nothing."""
    crossed = _Align.Left ^ _Text.Wrap
    joined = crossed | _Text.Tabs
    self.assertEqual(joined.value, 0x1401)
    self.assertEqual(repr(joined), '<CuteJoin>.0x1001|Tabs')
    self.assertEqual(repr(_Text.Tabs | crossed), '<CuteJoin>.Tabs|0x1001')
    self.assertEqual(joined.getNames(), ('0x1001', 'Tabs'))
    nothing = _Align.Left & _Text.Wrap
    self.assertEqual(repr(nothing | _Text.Tabs), '<CuteJoin>.Tabs')
    self.assertEqual(repr(nothing | nothing), '<CuteJoin>.0x0')

  def test_a_join_is_made_by_three_signs(self) -> None:
    """'join' takes '|', '&' or '^' and nothing else."""
    with self.assertRaises(ValueError):
      CuteJoin.join(_Text.Wrap, _Text.Tabs, '+')
