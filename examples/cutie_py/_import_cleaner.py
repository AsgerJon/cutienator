"""ImportCleaner takes the names never used out of the imports of a file
of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  from ._code_analysis import CodeAnalysis

  Edit = Tuple[int, int, Optional[List[str]]]


class ImportCleaner:
  """
  Takes out of the imports of a file the names 'CodeAnalysis' found
  never used: an import with no name left goes, the others are written
  again with the names kept, on one line, or in brackets over several
  when one line would pass 'WIDTH'. An import sharing a line with
  other code, after a ';', is left as it is.

  'createEdits' gives the edits, from the last line up, each the first
  and last line, from 1, and the lines that take their place, or None
  where the lines go.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def createEdits(cls, text: str, analysis: CodeAnalysis) -> List[Edit]:
    """Gives the edits that take the unused names out of a text."""
    lines = text.split('\n')
    edits = []
    for record in analysis.getUnusedImports():
      first, last, column = record['first'], record['last'], record['column']
      held = lines[first - 1:last]
      if any(';' in line for line in held) or held[0][:column].strip():
        continue
      kept = [pair for pair in record['names']
              if pair not in record['unused']]
      if not kept:
        edits.append((first, last, None))
        continue
      edits.append((first, last, cls.writeImport(record, kept)))
    return sorted(edits, key=lambda edit: -edit[0])

  @classmethod
  def writeImport(cls, record: dict,
                  kept: List[Tuple[str, Optional[str]]]) -> List[str]:
    """Gives the lines of an import of the names kept, each (name,
    name as) or (name, None): the record has the 'column' it begins at,
    the 'module', or None for 'import', and the 'level' of its dots."""
    indent = ' ' * record['column']
    words = ['%s as %s' % pair if pair[1] else pair[0] for pair in kept]
    if record['module'] is None:
      return ['%simport %s' % (indent, ', '.join(words))]
    head = '%sfrom %s%s import ' % (indent, '.' * record['level'],
                                    record['module'])
    line = head + ', '.join(words)
    if len(line) <= cls.WIDTH:
      return [line]
    lines, current = [], head + '('
    for index, word in enumerate(words):
      piece = word + (')' if index == len(words) - 1 else ',')
      joined = current + piece if current.endswith('(') else (
          current + ' ' + piece)
      if len(joined) > cls.WIDTH and not current.endswith('('):
        lines.append(current)
        joined = ' ' * (len(head) + 1) + piece
      current = joined
    lines.append(current)
    return lines

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  WIDTH = 79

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
