"""StyleOption is one option of how a plot of RainWork looks, as the
scheme of colors of a complex map, which the dialog of the line sets."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from ._formula_error import FormulaError

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Optional, Tuple


class StyleOption:
  """
  An option of the look of a kind of plot, or of the plane: a key, as
  the file keeps it, a label, as the dialog shows it, and a default.
  'getKind' tells which of four kinds it is:

  - 'choice': a choice among texts, shown as a list to pick from.
  - 'number': a number in a range, shown as a slider; 'digits' tells
    how many digits after the point it has, 0 for a whole number.
  - 'text': a line of text, shown as a field; a function given as
    'reader' may refuse a text, as a step of the grid that is no
    formula.
  - 'flag': on or off, shown as a box to check.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __option_key__ = None
  __option_label__ = None
  __option_default__ = None
  __option_choices__ = None
  __option_range__ = None
  __option_digits__ = 0
  __option_kind__ = None
  __option_reader__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKey(self) -> str:
    """Gives the key, as a '.rain' file keeps the option."""
    return self.__option_key__

  def getLabel(self) -> str:
    """Gives the label, as the dialog shows it."""
    return self.__option_label__

  def getDefault(self) -> Any:
    """Gives the value a plot has where the line sets none."""
    return self.__option_default__

  def getChoices(self) -> Optional[Tuple[str, ...]]:
    """Gives the texts to choose from, or None for a number."""
    return self.__option_choices__

  def getRange(self) -> Optional[Tuple[float, float]]:
    """Gives the smallest and the largest number, or None for a
    choice."""
    return self.__option_range__

  def getDigits(self) -> int:
    """Gives the digits after the point of a number; 0 for whole."""
    return self.__option_digits__

  def getKind(self) -> str:
    """Gives the kind: 'choice', 'number', 'text' or 'flag'."""
    return self.__option_kind__

  def isChoice(self) -> bool:
    """Tells whether the option is a choice among texts."""
    return self.__option_kind__ == 'choice'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Names the option and its default."""
    return '<StyleOption %s = %r>' % (self.getKey(), self.getDefault())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, key: str, label: str, default: Any,
               choices: Optional[Tuple[str, ...]] = None,
               bounds: Optional[Tuple[float, float]] = None,
               digits: int = 0, text: bool = False, flag: bool = False,
               reader: Optional[Callable[[str], Any]] = None) -> None:
    """
    An option of a key, a label and a default, of one kind: a choice
    among texts, a number between bounds, a text, which a reader may
    refuse, or a flag.

    Raises
    ------

    ValueError
      Not exactly one kind is given, or the default is not allowed.
    """
    kinds = [kind for kind, given in (
        ('choice', choices is not None), ('number', bounds is not None),
        ('text', text), ('flag', flag)) if given]
    if len(kinds) != 1:
      infoSpec = """The option '%s' is of one kind: give 'choices',
      'bounds', 'text' or 'flag', not %s."""
      raise ValueError(' '.join((infoSpec % (key, kinds)).split()))
    self.__option_key__ = key
    self.__option_label__ = label
    self.__option_kind__ = kinds[0]
    self.__option_reader__ = reader
    if choices is not None:
      self.__option_choices__ = tuple(choices)
    if bounds is not None:
      self.__option_range__ = (float(bounds[0]), float(bounds[1]))
    self.__option_digits__ = int(digits)
    self.__option_default__ = self.check(default)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def check(self, value: Any) -> Any:
    """
    Gives a value as the option holds it: a text of the choices, a
    number within the range, whole where 'digits' is 0, a text the
    reader takes, or a bool.

    Raises
    ------

    FormulaError
      The value is not of the option: no choice of it, no number in its
      range, a text its reader refuses, or no bool.
    """
    kind = self.__option_kind__
    if kind == 'flag':
      if not isinstance(value, bool):
        infoSpec = """The option '%s' is on or off, not %r."""
        raise FormulaError(infoSpec % (self.getLabel(), value))
      return value
    if kind == 'text':
      if not isinstance(value, str):
        infoSpec = """The option '%s' is a text, not %r."""
        raise FormulaError(infoSpec % (self.getLabel(), value))
      if self.__option_reader__ is not None:
        self.__option_reader__(value)
      return value
    if self.isChoice():
      if value not in self.__option_choices__:
        infoSpec = """The option '%s' is one of %s, not %r."""
        raise FormulaError(infoSpec % (
            self.getLabel(), ', '.join(self.__option_choices__), value))
      return value
    low, high = self.__option_range__
    try:
      number = float(value)
    except (TypeError, ValueError):
      number = math.nan
    if not low <= number <= high:
      infoSpec = """The option '%s' is a number from %g to %g, not %r."""
      raise FormulaError(infoSpec % (self.getLabel(), low, high, value))
    if not self.__option_digits__:
      return int(round(number))
    return number

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
