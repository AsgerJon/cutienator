"""CopyrightNotice puts the notice of copyright and license into a file
of Python, or brings its year up to date."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
import string
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple


class CopyrightNotice:
  """
  The notice of a file: the lines of a template, each a comment begun
  by 'PREFIX', with '$year', '$author' and '$file' filled in, as

    #  Apache-2.0 license
    #  Copyright (c) 2026 Ada Lovelace

  'apply' gives the text of a file with the notice: where the file has
  one already, a block of comments near its top that says 'Copyright',
  its year is brought up to date, '2025' becoming '2025-2026' in 2026;
  else the notice is put in right after the docstring of the module, or
  at the top, after a line '#!' and a line that names the encoding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _findHead(lines: List[str]) -> int:
    """Gives how many lines at the top must stay first: a line '#!' and
    a line that names the encoding."""
    count = 0
    if lines and lines[0].startswith('#!'):
      count = 1
    if len(lines) > count and re.match(r'^[ \t\f]*#.*coding[:=]',
                                       lines[count]):
      count += 1
    return count

  @staticmethod
  def _findDocstringEnd(text: str) -> Optional[int]:
    """Gives the number of the last line of the docstring of the module,
    from 1, or None when it has none or Python cannot read the text."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return None
    if not tree.body:
      return None
    first = tree.body[0]
    if isinstance(first, ast.Expr) and isinstance(
        getattr(first, 'value', None), ast.Constant) and isinstance(
            first.value.value, str):
      return getattr(first, 'end_lineno', first.lineno)
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  PREFIX = '#  '
  SEARCHED = 40
  YEARS = re.compile(r'(?i)(copyright\s*(?:\(c\)|©)?\s*)(\d{4})'
                     r'(?:\s*-\s*(\d{4}))?')

  #  Fallback Variables

  #  Private Variables
  __notice_template__ = None
  __notice_author__ = None
  __notice_year__ = None
  __notice_top__ = False

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def createLines(self, fileName: str) -> List[str]:
    """Gives the lines of the notice of a file, by its name."""
    filled = string.Template(self.__notice_template__).safe_substitute(
        year=self.__notice_year__, author=self.__notice_author__,
        file=fileName)
    return [(self.PREFIX + line).rstrip() for line in filled.split('\n')]

  def findNotice(self, lines: List[str], notice: List[str]
                 ) -> Optional[Tuple[int, int]]:
    """Gives the first and the last line, from 0, of the block of
    comments near the top that says 'Copyright' with a year, or holds a
    line of the notice; or None."""
    first = None
    searched = lines[:self.SEARCHED] + ['']
    for number, line in enumerate(searched):
      if line.lstrip().startswith('#'):
        if first is None:
          first = number
        continue
      if first is not None:
        block = lines[first:number]
        if any(self.YEARS.search(text) or (
            text.rstrip() in notice and len(text.strip()) > 1)
               for text in block):
          return first, number - 1
        first = None
    return None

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

  def __init__(self, template: str, author: str, year: int,
               top: bool = False) -> None:
    """The notice of a template, for an author and a year, put at the top
    with 'top', else after the docstring of the module."""
    self.__notice_template__ = template
    self.__notice_author__ = author
    self.__notice_year__ = int(year)
    self.__notice_top__ = bool(top)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _updateYear(self, line: str) -> str:
    """Gives a line of a notice with its last year made this year, as a
    range from its first year."""
    year = self.__notice_year__

    def replace(found: re.Match) -> str:
      first = int(found.group(2))
      last = int(found.group(3) or first)
      if last >= year:
        return found.group(0)
      return '%s%d-%d' % (found.group(1), first, year)

    return self.YEARS.sub(replace, line, count=1)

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

  def apply(self, text: str, fileName: str) -> str:
    """Gives the text of a file with its notice; see the class."""
    lines = text.split('\n')
    notice = self.createLines(fileName)
    found = self.findNotice(lines, notice)
    if found is not None:
      first, last = found
      lines[first:last + 1] = [self._updateYear(line)
                               for line in lines[first:last + 1]]
      return '\n'.join(lines)
    place = self._findHead(lines)
    if not self.__notice_top__:
      end = self._findDocstringEnd(text)
      if end is not None:
        place = max(place, end)
    if lines == ['']:
      return '\n'.join(notice) + '\n'
    lines[place:place] = notice
    return '\n'.join(lines)
