"""
CuteJoin is what members of enums and values of flags of different
kinds give, joined, as 'Qt.AlignLeft | Qt.TextWordWrap'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.keenum import KeeMeta
from worktoy.mcls import BaseMeta

from . import CuteFlags

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class CuteJoin:
  """
  Members of enums and values of flags joined by '|', '&' or '^' where
  they are not two values of one flags class, which stay a value of it:
  a member with a member of its enum or of another, or with a value of
  flags of another class, as 'Qt.AlignLeft | Qt.TextWordWrap |
  Qt.TextExpandTabs' for the 'int flags' of 'QPainter.drawText'. C++
  makes a plain number of them; Python does not. A join stays a join
  until it is handed to Qt: a function taking Qt's 'int' takes it, and
  the call takes its number, by 'int', only on its way to C++.

  - A join joins on with members, values of flags and other joins, and
    gives a join. A bare number is refused, as it is by the members
    themselves: 'join | 4' raises 'TypeError'.
  - 'value' is its number; 'int' gives it too.
  - Tolerance, as for the members: '==' answers for the number against
    anything else than a join; two joins are equal when their numbers
    are. The hash follows the number, as it has to. A 'bool' is no
    number of it. It is true where its number is not 0. A cute object
    is asked itself, with the join, on either side of '=='; see
    'CuteNum.__eq__'.
  - Its text names what was joined by '|', as
    '<CuteJoin>.AlignLeft|TextWordWrap'; one made by '&' or '^' is
    shown by its number, and so is such a join where it is joined on
    by '|', as '<CuteJoin>.0x1001|TextExpandTabs': the text names
    every bit the number holds.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPart(other: Any) -> Optional[Tuple[int, Tuple[str, ...]]]:
    """
    Gives the number of what a join takes, and the names it stands for:
    a join, a member of an enum, or a value of flags; None for anything
    else, a bare number and a 'bool' among them.
    """
    if isinstance(other, CuteJoin):
      return other.value, other.getNames()
    if isinstance(other, CuteFlags):
      return other.value, tuple(other._getParts())
    if isinstance(type(other), KeeMeta):
      return other.value, (other.name,)
    return None

  @classmethod
  def join(cls, left: Any, right: Any, sign: str) -> Any:
    """
    Gives the join of two, by '|', '&' or '^', or 'NotImplemented' where
    the right one is nothing a join takes, so Python says so.

    Raises
    ------

    ValueError
      The sign is none of the three.
    """
    first, second = cls.findPart(left), cls.findPart(right)
    if first is None or second is None:
      return NotImplemented
    if sign == '|':
      words = []
      for number, names in (first, second):
        #  A part made by '&' or '^' has no names: its bits are named
        #  by their number, so the text names every bit of the join.
        if names or not number:
          words.extend(names)
        else:
          words.append(hex(number))
      return cls(first[0] | second[0], (*words,))
    if sign == '&':
      return cls(first[0] & second[0], ())
    if sign == '^':
      return cls(first[0] ^ second[0], ())
    raise ValueError("A join is made by '|', '&' or '^', not %r." % (sign,))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __join_value__ = 0
  __join_names__ = ()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @property
  def value(self) -> int:
    """The number of the join, as C++ joins it."""
    return self.__join_value__

  def getNames(self) -> Tuple[str, ...]:
    """Gives the names joined by '|', with the number of a part made by
    '&' or '^' among them, as '0x1001'; none for a join by '&' or
    '^'."""
    return self.__join_names__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __or__(self, other: Any) -> Any:
    return CuteJoin.join(self, other, '|')

  def __ror__(self, other: Any) -> Any:
    return CuteJoin.join(other, self, '|')

  def __and__(self, other: Any) -> Any:
    return CuteJoin.join(self, other, '&')

  def __rand__(self, other: Any) -> Any:
    return CuteJoin.join(other, self, '&')

  def __xor__(self, other: Any) -> Any:
    return CuteJoin.join(self, other, '^')

  def __rxor__(self, other: Any) -> Any:
    return CuteJoin.join(other, self, '^')

  def __int__(self) -> int:
    return self.__join_value__

  def __bool__(self) -> bool:
    return True if self.__join_value__ else False

  def __eq__(self, other: Any) -> Any:
    """Two joins are equal when their numbers are; against anything else
    a join answers as its number does. A 'bool' is no number of it. A
    cute object is asked itself, with the join, as by a member of an
    enum: 'NotImplemented'; see 'CuteNum.__eq__'."""
    if isinstance(other, CuteJoin):
      return self.value == other.value
    if type(other) is bool:
      return False
    found = CuteJoin.findPart(other)
    if found is not None:
      return self.value == found[0]
    if isinstance(type(other), BaseMeta):
      return NotImplemented
    return self.value == other

  def __hash__(self) -> int:
    return hash(self.__join_value__)

  def __repr__(self) -> str:
    if self.__join_names__:
      return '<CuteJoin>.%s' % '|'.join(self.__join_names__)
    return '<CuteJoin>.%s' % hex(self.__join_value__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, value: int, names: Tuple[str, ...] = ()) -> None:
    """
    A join of a number, and the names it stands for.

    Raises
    ------

    TypeError
      The number is no 'int', or is a 'bool'.
    """
    if not isinstance(value, int) or isinstance(value, bool):
      raise TypeError('A join holds a number, not %r.' % (value,))
    self.__join_value__ = value
    self.__join_names__ = tuple(names)
