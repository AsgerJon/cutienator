"""
AskedThroughQt is what the tests are built on that ask an abstract method of
Qt as it is asked on an object Qt itself made: Python hands the call to C++,
and C++ calls what a class of a program wrote. What arrives there has to be
what was handed over, and what it answers has to come back.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, List, Tuple

from tests.called_by_name import asQts, written
from tests.noted_test import NotedTest, plain


class AskedThroughQt(NotedTest):
  """Gives an object that answers by a table, and asks it."""

  def assertAsked(self, base: type, *steps: Tuple[str, tuple, Any],
                  look: Callable[[Any], Any] = plain) -> Any:
    """
    Asks the functions of a class of Qt one after the other, each through
    C++, and asserts that the program was asked once, with those arguments,
    and that its answer came back.

    Parameters
    ----------

    base : type
      The class of Qt.

    *steps : Tuple[str, tuple, Any]
      The name of a function, what it is handed, and what the program
      answers. One name may come again, with another answer.

    look : Callable[[Any], Any]
      Gives what is compared of an argument and of an answer. It is asked
      during the call: some things are lent for no longer.

    Returns
    -------

    Any
      The object of the program, whose class has the calls in 'came'.
    """
    came, now = [], []  # type: List[Any], List[Any]

    def write(name: str) -> Callable:
      """Gives the function for a name."""

      def own(self, *args: Any) -> Any:
        """Notes the call, and gives the answer whose turn it is."""
        came.append((name,) + tuple(look(each) for each in args))
        return now[-1]

      own.__name__ = name
      return own

    #  'written' has a function for all that Qt leaves open.
    whole = written(base)
    space = {name: write(name) for name, _, _ in steps}
    space.update({'__module__': __name__, 'came': came,
                  '__qualname__': 'Asked%s' % base.__name__})
    one = type(base)('Asked%s' % base.__name__, (whole,), space)()
    for name, args, answer in steps:
      with self.subTest(base=base.__name__, name=name, args=len(args)):
        del came[:]
        now.append(answer)
        with asQts(one):
          given = getattr(base, name)(one, *args)
        self.assertEqual(look(given), look(answer))
        self.assertEqual(
            came, [(name,) + tuple(look(each) for each in args)])
    return one
