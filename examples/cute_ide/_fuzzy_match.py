"""FuzzyMatch tells how well a few letters typed match a name, as the
pickers of Cute IDE need."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Pattern, Tuple


class FuzzyMatch:
  """
  Matches letters typed against a name the way the pickers of Cute IDE
  do: the letters must come in the name in their order, not next to
  each other, and case does not count. 'score' says how well: letters at
  the start of the name, at the start of a word in it (after '_', '.',
  '/', a space, or a capital after a small letter) and next to each
  other count most. So 'cw' finds 'CodeWindow' before 'clockwork'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def createFilter(typed: str) -> Pattern:
    """Gives a pattern that finds quickly whether a name can match at
    all, to leave out most names before scoring."""
    return re.compile('.*?'.join(re.escape(c) for c in typed), re.I)

  @staticmethod
  def isWordStart(name: str, index: int) -> bool:
    """Tells whether a word begins at an index of a name."""
    if index == 0:
      return True
    before, here = name[index - 1], name[index]
    if before in '_./\\- ':
      return True
    return before.islower() and here.isupper()

  @classmethod
  def score(cls, typed: str, name: str) -> Optional[Tuple[float, List[int]]]:
    """Gives how well the letters typed match a name, higher is better,
    and where each letter matched; or None when they do not."""
    if not typed:
      return 0.0, []
    lowered, wanted = name.lower(), typed.lower()
    places, index = [], 0
    for letter in wanted:
      found = cls._findBest(name, lowered, letter, index, places)
      if found < 0:
        return None
      places.append(found)
      index = found + 1
    points = 0.0
    for number, place in enumerate(places):
      if place == 0:
        points += 12
      elif cls.isWordStart(name, place):
        points += 8
      if number and place == places[number - 1] + 1:
        points += 6
      if name[place] == typed[number]:
        points += 1
    points -= 0.5 * (places[-1] - places[0] - len(places) + 1)
    points -= 0.05 * len(name)
    if lowered.startswith(wanted):
      points += 20
    elif wanted in lowered:
      points += 10
    return points, places

  @classmethod
  def _findBest(cls, name: str, lowered: str, letter: str, start: int,
                places: List[int]) -> int:
    """Gives where to match a letter from an index: next to the letter
    before if it is there, else at the start of a word if one is, else
    the first place."""
    first = lowered.find(letter, start)
    if first < 0:
      return -1
    if places and first == places[-1] + 1:
      return first
    index = first
    while index >= 0:
      if cls.isWordStart(name, index):
        return index
      index = lowered.find(letter, index + 1)
    return first

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
