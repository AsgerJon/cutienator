"""
NotedTest is what the tests are built on that have a class of a program take
what Qt asks of an object, note it with what was handed over and what came
back, and hand it on to Qt's own.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import Any, Callable, List, Tuple

from cutienator.cute import CuteFlags, CuteJoin, CuteNum
from cutienator.QtCore import QByteArray, QModelIndex, QUrl, QVariant

from tests.kept_test import KeptTest


def plain(one: Any) -> Any:
  """Gives what can be kept of a thing Qt may take back: its value where
  that is short, and else the name of its class."""
  if one is None or isinstance(one, (bool, int, float, str, bytes)):
    return one
  if isinstance(one, QVariant):
    return plain(one.value()) if one.isValid() else None
  if isinstance(one, QModelIndex):
    return (one.row(), one.column()) if one.isValid() else None
  if isinstance(one, QByteArray):
    return bytes(one)
  if isinstance(one, QUrl):
    return one.toString()
  if isinstance(one, (CuteNum, CuteFlags, CuteJoin)):
    return one
  return type(one).__name__


class NotedTest(KeptTest):
  """Gives the class of a program that notes, and hears signals."""

  @staticmethod
  def noting(base: type, *names: str) -> type:
    """
    Gives a class built on one of Qt's that takes the functions named, hands
    each call on, and notes it in 'notes', a list of the class: the name,
    what was handed over, and what came back.

    Parameters
    ----------

    base : type
      The class of Qt.

    *names : str
      The functions it writes itself.
    """

    def write(name: str) -> Callable:
      """Gives the function for a name."""

      def own(self, *args: Any) -> Any:
        """Hands the call on, and notes it."""
        given = tuple(plain(each) for each in args)
        out = getattr(super(made, self), name)(*args)
        notes.append((name, given, plain(out)))
        return out

      own.__name__ = name
      return own

    notes = []  # type: List[Tuple[str, tuple, Any]]
    space = {name: write(name) for name in names}
    space.update({'__module__': __name__, 'notes': notes,
                  '__qualname__': 'Noting%s' % base.__name__})
    made = type(base)('Noting%s' % base.__name__, (base,), space)
    return made

  def assertNoted(self, one: Any, name: str, *args: Any,
                  gives: Any = None) -> None:
    """Asserts that a function was called with these, and gave that."""
    found = [note[1:] for note in type(one).notes if note[0] == name]
    self.assertIn((args, gives), found, name)

  def assertTold(self, one: Any, name: str, *args: Any) -> None:
    """Asserts that who is connected to a signal hears of it once, with
    just what a program tells by it, and no more once it is parted. An
    object of another thread tells it a moment later."""
    heard = []

    def hear(*given: Any) -> None:
      """Notes what came."""
      heard.append(given)

    signal = getattr(one, name)
    signal.connect(hear)
    signal.emit(*args)
    self.until(lambda: heard)
    self.assertEqual(heard, [args], name)
    signal.disconnect(hear)
    signal.emit(*args)
    self.assertEqual(len(heard), 1, name)
