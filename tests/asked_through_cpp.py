"""
AskedThroughCpp is what the tests are built on that call a function of a
class of Qt the way it goes for an object Qt made: Python asks C++, and C++
asks the object. The object here is one of a program, so what C++ hands on
comes back to the test, and what the test answers goes the same way back.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Tuple

from tests.called_by_name import asQts, written
from tests.kept_test import KeptTest


class AskedThroughCpp(KeptTest):
  """Gives functions for what goes through C++ and comes back."""

  def assertSame(self, given: Any, wanted: Any) -> None:
    """Fails unless both are one object, or stand for one of C++, or are
    values that are equal."""
    if given is wanted:
      return
    ugly = [getattr(each, 'uglySide', None) for each in (given, wanted)]
    if None not in ugly and (
        ugly[0].getAddress() == ugly[1].getAddress()):
      return
    self.assertEqual(given, wanted)

  def asked(self, base: type, name: str, *args: Any, answer: Any = None,
            make: Tuple[Any, ...] = (), **more: Any) -> Any:
    """
    Calls a function of a class of Qt on an object of a program that writes
    it, through C++. Fails unless the program was called once with what the
    test handed over, and the test got what the program answered.

    Parameters
    ----------

    base : type
      The class of Qt.

    name : str
      The function.

    *args : Any
      What it is handed.

    answer : Any
      What the program answers.

    make : Tuple[Any, ...]
      What the constructor is handed.

    **more : Any
      What the program answers to other functions.

    Returns
    -------

    Any
      The object of the program.
    """
    with self.subTest(base=base.__qualname__, name=name):
      kind = written(base, **{name: answer}, **more)
      one = kind(*make)
      one.uglySide.getAddress()
      del kind.heard[:]
      with asQts(one):
        got = getattr(base, name)(one, *args)
      heard = [given for word, given in kind.heard if word == name]
      self.assertEqual(len(heard), 1)
      self.assertEqual(len(heard[0]), len(args))
      for given, wanted in zip(heard[0], args):
        self.assertSame(given, wanted)
      self.assertSame(got, answer)
      return one
