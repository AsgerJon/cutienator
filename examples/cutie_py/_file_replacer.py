"""FileReplacer replaces what a search of Find in Files finds, Replace in
Files as PyCharm names it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from ._text_search import TextSearch


class FileReplacer:
  """
  Replace in Files as a plain function of a text: 'replaceText' gives
  the text with each place a search finds replaced, see 'TextSearch',
  and how many places; a regular expression's groups are put into the
  replacement, as '\\1'. A place found that is empty, as by '^', is left
  as it is, as Find in Files does not show it.

  'checkReplacement' tells, before any file changes, whether a
  replacement suits a search: a regular expression's replacement must
  name only groups it has.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def replaceText(text: str, search: TextSearch,
                  replacement: str) -> Tuple[str, int]:
    """Gives a text with the places found replaced, and how many."""
    if search.isEmpty():
      return text, 0
    pieces, place, count = [], 0, 0
    for match in search.getPattern().finditer(text):
      if match.end() == match.start():
        continue
      pieces.append(text[place:match.start()])
      pieces.append(search.expand(match, replacement))
      place = match.end()
      count += 1
    pieces.append(text[place:])
    return ''.join(pieces), count

  @staticmethod
  def checkReplacement(search: TextSearch, replacement: str) -> None:
    """
    Raises where a replacement does not suit a search.

    Raises
    ------

    ValueError
      The search is a regular expression, and the replacement names a
      group it does not have, or has an escape Python does not read.
    """
    if not search.isRegex():
      return
    try:
      #  Python reads the replacement before it looks for a place, so an
      #  empty text tells what it makes of it.
      search.getPattern().sub(replacement, '')
    except (re.error, IndexError) as refusal:
      raise ValueError('The replacement does not suit the expression: '
                       '%s.' % refusal) from None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
