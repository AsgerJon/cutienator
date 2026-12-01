"""LiveTemplates are the short words that Tab makes into code, 'main'
into the test of '__main__', 'iter' into a loop, as PyCharm's live
templates."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Stop = Tuple[str, int, int]


class LiveTemplates:
  """
  The templates, each a word and a body: 'BUILT_IN', those CutiePy
  comes with, and the user's, the setting 'liveTemplates', which go
  before them, a body '' taking one of CutiePy's away.

  In a body, '$NAME$' is a field the user fills in, in the order the
  fields first stand, Tab going on to the next; a field that stands
  more than once is written in each place as it is filled in the
  first. It begins as its default of 'DEFAULTS', or as its name in
  small letters. '$END$' is where the cursor goes after the last field,
  the end of the body where it has none. '$$' is a dollar. Each tab at
  the start of a line of a body is a step of indentation of the style,
  and each line after the first begins with the indentation of the line
  the word stood on.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def collect(cls, own: Dict[str, str]) -> Dict[str, str]:
    """Gives the templates in use: CutiePy's, with the user's in place,
    those with an empty body left out."""
    made = {word: body for word, (_, body) in cls.BUILT_IN.items()}
    made.update(own)
    return {word: body for word, body in made.items() if body}

  @classmethod
  def describe(cls, word: str) -> str:
    """Gives what a template of CutiePy makes, '' for one of the
    user's."""
    return cls.BUILT_IN.get(word, ('', ''))[0]

  @staticmethod
  def findWord(before: str, after: str) -> Optional[str]:
    """Gives the word that ends at the cursor, the text of the line
    before it and after it given, or None where there is none, or the
    cursor is inside a word."""
    match = re.search(r'[A-Za-z_][A-Za-z0-9_]*$', before)
    if match is None or re.match(r'[A-Za-z0-9_]', after):
      return None
    return match.group()

  @classmethod
  def expand(cls, body: str, indent: str,
             unit: str) -> Tuple[str, List[Stop], int]:
    """
    Gives the text of a body, its fields filled with their defaults,
    where each stands in it, (name, start, end), in the order of the
    fields, each in the order it stands, and where the end is.

    Raises
    ------

    ValueError
      A '$' opens no field: a field not closed, or a name that is no
      word of capitals.
    """
    lines = []
    for number, line in enumerate(body.split('\n')):
      tabs = len(line) - len(line.lstrip('\t'))
      lines.append((indent if number else '') + unit * tabs + line[tabs:])
    source = '\n'.join(lines)
    made, stops, end, place = [], [], None, 0
    length = 0
    order: List[str] = []
    while place < len(source):
      sign = source.find('$', place)
      if sign < 0:
        made.append(source[place:])
        length += len(source) - place
        break
      made.append(source[place:sign])
      length += sign - place
      close = source.find('$', sign + 1)
      if close < 0:
        raise ValueError('A field of the template is not closed: %r.' % (
            source[sign:sign + 20]))
      name = source[sign + 1:close]
      place = close + 1
      if not name:
        made.append('$')
        length += 1
        continue
      if name == 'END':
        end = length
        continue
      if not re.fullmatch(r'[A-Z][A-Z0-9_]*', name):
        raise ValueError("'$%s$' is no field: a field is a name in "
                         'capitals.' % name)
      shown = cls.DEFAULTS.get(name, name.lower())
      if name not in order:
        order.append(name)
      stops.append((name, length, length + len(shown)))
      made.append(shown)
      length += len(shown)
    stops.sort(key=lambda stop: order.index(stop[0]))
    return ''.join(made), stops, length if end is None else end

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  CutiePy's templates, by word: what each makes, and its body.
  BUILT_IN: Dict[str, Tuple[str, str]] = {
      'main': ("The test of '__main__'",
               "if __name__ == '__main__':\n\t$END$"),
      'iter': ('A loop over an iterable',
               'for $VAR$ in $ITERABLE$:\n\t$END$'),
      'itere': ('A loop over an iterable, counting',
                'for $INDEX$, $VAR$ in enumerate($ITERABLE$):\n\t$END$'),
      'compl': ('A list comprehension',
                '[$VAR$ for $VAR$ in $ITERABLE$]$END$'),
      'compli': ('A list comprehension with a condition',
                 '[$VAR$ for $VAR$ in $ITERABLE$ if $CONDITION$]$END$'),
      'compd': ('A dict comprehension',
                '{$KEY$: $VALUE$ for $KEY$, $VALUE$ in $ITERABLE$}$END$'),
      'try': ('try / except',
              'try:\n\t$END$\nexcept $EXCEPTION$ as exception:\n\traise'),
      'with': ('A with statement', 'with $CONTEXT$ as $NAME$:\n\t$END$'),
      'def': ('A function',
              'def $NAME$($PARAMETERS$) -> $RETURN$:\n\t"""$DOC$"""\n'
              '\t$END$'),
      'prop': ('A property',
               '@property\ndef $NAME$(self) -> $RETURN$:\n\t"""$DOC$"""\n'
               '\treturn self.__$NAME$__$END$'),
      'super': ('A call of the parent', 'super().$METHOD$($END$)'),
      'p': ('print()', 'print($END$)'),
      'bp': ('breakpoint()', 'breakpoint()$END$'),
  }
  #  What a field begins as, by its name.
  DEFAULTS: Dict[str, str] = {
      'VAR': 'item', 'ITERABLE': 'items', 'INDEX': 'index',
      'CONDITION': 'condition', 'KEY': 'key', 'VALUE': 'value',
      'EXCEPTION': 'Exception', 'CONTEXT': 'context', 'NAME': 'name',
      'PARAMETERS': '', 'RETURN': 'None', 'DOC': 'What it does.',
      'METHOD': '__init__',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
