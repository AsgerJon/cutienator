"""ThreeWayMerge merges two versions of a text made from one base: every
change only one side made is taken, and where both changed the same
lines differently a conflict is left to choose."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import difflib
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Sequence, Tuple

  Chunk = Tuple[str, List[str], List[str], List[str]]
  Hunk = Tuple[int, int, int, int]


class ThreeWayMerge:
  """
  A merge of 'ours' and 'theirs', two versions of a text made from a
  'base', by lines, as git's merge does it: 'merge' gives the chunks of
  the result in order, each (kind, base, ours, theirs), its lines from
  each side:

  - 'same', where neither side changed the base;
  - 'ours' or 'theirs', where one side alone changed it, its lines taken;
  - 'both', where both made the very same change, taken once;
  - 'conflict', where both changed the same lines, or lines next to each
    other, differently.

  'render' gives the text of the result, each conflict as its choice
  says, 'ours', 'theirs', 'both' (ours, then theirs) or 'base', or, not
  chosen yet, between git's markers, '<<<<<<< ours', '=======' and
  '>>>>>>> theirs', and where each conflict lies in it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findHunks(base: List[str], side: List[str]) -> List[Hunk]:
    """Gives where a side differs from the base, each (start and end in
    the base, start and end in the side)."""
    matcher = difflib.SequenceMatcher(None, base, side, autojunk=False)
    return [(b1, b2, s1, s2) for tag, b1, b2, s1, s2 in
            matcher.get_opcodes() if tag != 'equal']

  @classmethod
  def merge(cls, base: str, ours: str, theirs: str) -> List[Chunk]:
    """Gives the chunks of the merge of two versions of a base, see the
    class."""
    lines = (base.splitlines(True), ours.splitlines(True),
             theirs.splitlines(True))
    baseLines, ourLines, theirLines = lines
    ourHunks = cls._findHunks(baseLines, ourLines)
    theirHunks = cls._findHunks(baseLines, theirLines)
    tagged = sorted([(h[0], h[1], 'ours') for h in ourHunks] + [
        (h[0], h[1], 'theirs') for h in theirHunks])
    regions = []
    for b1, b2, side in tagged:
      if regions and (b1 < regions[-1][1] or (
          b1 == regions[-1][1] and side not in regions[-1][2]) or (
          b1 == regions[-1][0] == regions[-1][1])):
        start, end, sides = regions[-1]
        regions[-1] = (start, max(end, b2), sides | {side})
      else:
        regions.append((b1, b2, {side}))
    chunks, place = [], 0
    for start, end, sides in regions:
      if start > place:
        chunks.append(('same', baseLines[place:start],
                       baseLines[place:start], baseLines[place:start]))
      ourPart = ourLines[cls._mapStart(ourHunks, start):cls._mapEnd(
          ourHunks, end)]
      theirPart = theirLines[cls._mapStart(theirHunks, start):cls._mapEnd(
          theirHunks, end)]
      basePart = baseLines[start:end]
      if sides == {'ours'}:
        kind = 'ours'
      elif sides == {'theirs'}:
        kind = 'theirs'
      elif ourPart == theirPart:
        kind = 'both'
      else:
        kind = 'conflict'
      chunks.append((kind, basePart, ourPart, theirPart))
      place = end
    if place < len(baseLines):
      rest = baseLines[place:]
      chunks.append(('same', rest, rest, rest))
    return chunks

  @staticmethod
  def _mapStart(hunks: List[Hunk], place: int) -> int:
    """Gives the line of a side where a region of the base starting at a
    line starts: after every change of the side before it."""
    shift = 0
    for b1, b2, s1, s2 in hunks:
      if b2 <= place and b1 < place:
        shift += (s2 - s1) - (b2 - b1)
    return place + shift

  @staticmethod
  def _mapEnd(hunks: List[Hunk], place: int) -> int:
    """Gives the line of a side where a region of the base ending at a
    line ends: after every change of the side up to it, an insertion at
    it included."""
    shift = 0
    for b1, b2, s1, s2 in hunks:
      if b2 <= place:
        shift += (s2 - s1) - (b2 - b1)
    return place + shift

  @staticmethod
  def countConflicts(chunks: Sequence[Chunk]) -> int:
    """Gives how many conflicts the chunks hold."""
    return sum(1 for chunk in chunks if chunk[0] == 'conflict')

  @staticmethod
  def render(chunks: Sequence[Chunk],
             choices: Optional[Dict[int, str]] = None
             ) -> Tuple[str, List[Tuple[int, int]]]:
    """
    Gives the text of the result, each conflict as chosen by its number,
    from 0, see the class, and where each conflict lies in it, its first
    line and the line after it, from 0.

    Raises
    ------

    ValueError
      A choice is none of 'ours', 'theirs', 'both' and 'base'.
    """
    out, places, number = [], [], 0
    for kind, base, ours, theirs in chunks:
      if kind == 'same':
        out.extend(base)
      elif kind in ('ours', 'both'):
        out.extend(ours)
      elif kind == 'theirs':
        out.extend(theirs)
      else:
        choice = (choices or {}).get(number)
        start = len(out)
        if choice is None:
          ends = [one if one.endswith('\n') else one + '\n'
                  for one in ours + ['=======\n'] + theirs]
          ends = ends[:len(ours)] + ends[len(ours) + 1:]
          out.append('<<<<<<< ours\n')
          out.extend(ends[:len(ours)])
          out.append('=======\n')
          out.extend(ends[len(ours):])
          out.append('>>>>>>> theirs\n')
        elif choice == 'ours':
          out.extend(ours)
        elif choice == 'theirs':
          out.extend(theirs)
        elif choice == 'both':
          if ours and not ours[-1].endswith('\n'):
            ours = ours[:-1] + [ours[-1] + '\n']
          out.extend(ours + theirs)
        elif choice == 'base':
          out.extend(base)
        else:
          raise ValueError("A choice is 'ours', 'theirs', 'both' or "
                           "'base', not %r." % (choice,))
        places.append((start, len(out)))
        number += 1
    return ''.join(out), places
