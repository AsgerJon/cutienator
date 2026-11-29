"""TextSearch is what the find bar and Find in Files of Cute IDE look
for."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Match, Optional, Pattern, Tuple


class TextSearch:
  """
  What is looked for: a text, or a regular expression of Python, with
  or without case, as a whole word or anywhere. 'findAll' gives where it
  is in a text, in characters. A regular expression Python refuses
  raises 're.error' when the search is made, so the find bar can say
  why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most places 'findAll' gives, so a search for 'e' in a big file
  #  stays quick.
  LIMIT = 10000

  #  Fallback Variables

  #  Private Variables
  __search_text__ = None
  __search_case__ = False
  __search_words__ = False
  __search_regex__ = False
  __search_pattern__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getText(self) -> str:
    """Gives what is looked for."""
    return self.__search_text__

  def isEmpty(self) -> bool:
    """Tells whether nothing is looked for."""
    return not self.__search_text__

  def isRegex(self) -> bool:
    """Tells whether the text is a regular expression."""
    return self.__search_regex__

  def getPattern(self) -> Pattern:
    """Gives the pattern of Python the search makes.

    Raises
    ------

    re.error
      The text is a regular expression Python refuses.
    """
    if self.__search_pattern__ is None:
      text = self.__search_text__
      body = text if self.__search_regex__ else re.escape(text)
      if self.__search_words__:
        body = r'\b(?:%s)\b' % body
      flags = re.MULTILINE | (0 if self.__search_case__ else re.IGNORECASE)
      self.__search_pattern__ = re.compile(body, flags)
    return self.__search_pattern__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __eq__(self, other: object) -> bool:
    """Searches are the same when they look for the same thing."""
    if not isinstance(other, TextSearch):
      return NotImplemented
    return self._getKey() == other._getKey()

  def __hash__(self) -> int:
    """Hashed as what it looks for."""
    return hash(self._getKey())

  def _getKey(self) -> Tuple[str, bool, bool, bool]:
    """Gives what makes the search what it is."""
    return (self.__search_text__, self.__search_case__,
            self.__search_words__, self.__search_regex__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str, case: bool = False, words: bool = False,
               regex: bool = False) -> None:
    """A search for a text; whether case counts, whether only whole
    words are found, and whether the text is a regular expression."""
    self.__search_text__ = text
    self.__search_case__ = bool(case)
    self.__search_words__ = bool(words)
    self.__search_regex__ = bool(regex)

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

  def findAll(self, text: str, limit: Optional[int] = None
              ) -> List[Tuple[int, int]]:
    """Gives the start and end of each place the search finds in a text,
    in characters, no more than a limit. A regular expression that finds
    nothing long, as '^', finds nothing."""
    if self.isEmpty():
      return []
    found = []
    limit = self.LIMIT if limit is None else limit
    for match in self.getPattern().finditer(text):
      if match.end() > match.start():
        found.append(match.span())
        if len(found) >= limit:
          break
    return found

  def expand(self, match: Match, replacement: str) -> str:
    """Gives what a place found is replaced by: the replacement itself,
    or, for a regular expression, with its groups put in, as '\\1'."""
    if self.__search_regex__:
      return match.expand(replacement)
    return replacement
