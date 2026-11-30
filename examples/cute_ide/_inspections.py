"""Inspections lists what Cute IDE checks in a file of Python, each
check with a name, what it means and whether it is on."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Tuple

  Entry = Tuple[str, str, str, str, str, bool]


class Inspections:
  """
  Every check Cute IDE makes of a file of Python beside Python's own
  refusal, which is always shown: the checks of a careful reader, in
  the group 'Python', and the rules of PEP 8, the style guide of
  Python, in the group 'PEP 8', each by its code as pycodestyle and
  PyCharm give it, as 'E302', with a title and an explanation, so
  nobody has to look a code up.

  An entry is (key, group, title, explanation, severity, on): the key
  is the code of a rule of PEP 8, or a name for the others; the
  severity one of 'Problem'; 'on' whether the check is made unless the
  settings say otherwise. The settings keep only what differs: a dict
  of 'on' or 'off' by key, in 'IdeSettings' as 'inspections'.

  Two rules of PEP 8 follow the settings of Code Style: E111, the size
  of a step of indentation, and E501, the length of a line.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  GROUPS = ('Python', 'PEP 8')
  ENTRIES = (
      ('compileWarning', 'Python', 'Warnings of Python itself',
       "What Python warns of as it compiles the file, as an invalid "
       "escape in a string: '\\d' where '\\\\d' or r'\\d' is meant.",
       'warning', True),
      ('unusedImport', 'Python', 'An import never used',
       'A name imported and never read in the file; not in a file '
       "'__init__.py', which imports to give names on.",
       'weak', True),
      ('unusedLocal', 'Python', 'A local variable never read',
       'A variable of a function given a value and never read; a name '
       "beginning with '_' is left alone.", 'weak', True),
      ('emptyFString', 'Python', 'An f-string without placeholders',
       "f'hello' has nothing to fill in; 'hello' is the same.",
       'weak', True),
      ('mutableDefault', 'Python', 'A mutable default argument',
       'def add(item, items=[]): the one list is shared by every call. '
       'Use None and make the list in the function.', 'warning', True),
      ('unreachable', 'Python', 'Code that never runs',
       "A statement after a 'return', 'raise', 'break' or 'continue' "
       'in the same block.', 'warning', True),
      ('shadowedBuiltin', 'Python', 'A name that hides a built-in',
       "A variable, argument, function or import named as a built-in, "
       "as 'list', 'id' or 'type', which then cannot be reached there.",
       'weak', True),
      ('E101', 'PEP 8', 'Indentation mixes tabs and spaces',
       'The indentation of a line holds both tabs and spaces.',
       'weak', True),
      ('W191', 'PEP 8', 'Indentation with tabs',
       'PEP 8 indents with spaces only.', 'weak', True),
      ('E111', 'PEP 8', 'Indentation not a step of the indent size',
       'A line indented by a number of spaces that is not a multiple of '
       'the step the editor indents the file by: the one the file has '
       'when Code Style says to keep it, else the indent size of Code '
       'Style. PEP 8 itself asks for 4.', 'weak', True),
      ('E117', 'PEP 8', 'Over-indented',
       'A block indented more than one step deeper than its header.',
       'weak', True),
      ('E201', 'PEP 8', 'Space after an opening bracket',
       "spam( ham[ 1 ] ) instead of spam(ham[1]).", 'weak', True),
      ('E202', 'PEP 8', 'Space before a closing bracket',
       "spam(ham[1] ) instead of spam(ham[1]).", 'weak', True),
      ('E203', 'PEP 8', 'Space before a comma, semicolon or colon',
       "x , y instead of x, y; if x : instead of if x:.", 'weak', True),
      ('E211', 'PEP 8', 'Space before the bracket of a call or index',
       "spam (1) or items [0] instead of spam(1) or items[0].",
       'weak', True),
      ('E221', 'PEP 8', 'More than one space before an operator',
       "x  = 1 instead of x = 1.", 'weak', True),
      ('E222', 'PEP 8', 'More than one space after an operator',
       "x =  1 instead of x = 1.", 'weak', True),
      ('E225', 'PEP 8', 'No space around an operator',
       "i=i+1 or a==b: one space on each side of an assignment, a "
       "comparison, '->' and ':='; and the same on both sides of any "
       'operator.', 'weak', True),
      ('E226', 'PEP 8', 'No space around an arithmetic operator',
       "a*b+c instead of a * b + c. Off by default, as in pycodestyle: "
       'PEP 8 allows c = a*b + c to show priority.', 'weak', False),
      ('E231', 'PEP 8', 'No space after a comma, semicolon or colon',
       "f(a,b) or {'x':1} instead of f(a, b) or {'x': 1}; a slice, "
       'items[1:2], is left alone.', 'weak', True),
      ('E251', 'PEP 8', 'Spaces around the = of a keyword argument',
       "f(x = 1) or def f(x = 1) instead of f(x=1) and def f(x=1).",
       'weak', True),
      ('E252', 'PEP 8', 'No spaces around the = of an annotated default',
       "def f(x: int=1) instead of def f(x: int = 1).", 'weak', True),
      ('E261', 'PEP 8', 'Fewer than two spaces before an inline comment',
       "x = 1 # set instead of x = 1  # set.", 'weak', True),
      ('E262', 'PEP 8', "An inline comment not begun by '# '",
       "x = 1  #set instead of x = 1  # set.", 'weak', True),
      ('E265', 'PEP 8', "A block comment not begun by '# '",
       "#set the name instead of # set the name; '#!' on the first line "
       'is left alone.', 'weak', True),
      ('E266', 'PEP 8', "More than one '#' to begin a block comment",
       "## note instead of # note.", 'weak', True),
      ('E271', 'PEP 8', 'More than one space after a keyword',
       "x in  items instead of x in items.", 'weak', True),
      ('E272', 'PEP 8', 'More than one space before a keyword',
       "x  in items instead of x in items.", 'weak', True),
      ('E275', 'PEP 8', 'No space after a keyword',
       "if(x) or not(y) instead of if (x) or not (y).", 'weak', True),
      ('W291', 'PEP 8', 'Spaces at the end of a line',
       'A line ends with spaces or tabs.', 'weak', True),
      ('W293', 'PEP 8', 'Spaces on a blank line',
       'A line holds nothing but spaces or tabs.', 'weak', True),
      ('W292', 'PEP 8', 'No line break at the end of the file',
       'The last line of the file is not ended by a line break.',
       'weak', True),
      ('W391', 'PEP 8', 'Blank lines at the end of the file',
       'The file ends with blank lines after its last line.',
       'weak', True),
      ('E301', 'PEP 8', 'No blank line before a method',
       'A method follows other code of its class with no blank line '
       'between.', 'weak', True),
      ('E302', 'PEP 8', 'Fewer than 2 blank lines before a top-level '
       'def or class',
       'A function or class at the top of the file has fewer than two '
       'blank lines before it, or before its decorators and comments.',
       'weak', True),
      ('E303', 'PEP 8', 'Too many blank lines',
       'More than two blank lines in a row at the top of the file, more '
       'than one inside a def or class.', 'weak', True),
      ('E304', 'PEP 8', 'A blank line after a decorator',
       "@property, a blank line, then def x(self): the decorator and its "
       'def belong together.', 'weak', True),
      ('E305', 'PEP 8', 'Fewer than 2 blank lines after a def or class',
       'Code at the top of the file follows a function or class with '
       'fewer than two blank lines between.', 'weak', True),
      ('E306', 'PEP 8', 'No blank line before a nested def',
       'A function or class inside a function follows other code with '
       'no blank line between.', 'weak', True),
      ('E401', 'PEP 8', 'Several imports on one line',
       'import os, sys instead of an import on a line of its own.',
       'weak', True),
      ('E402', 'PEP 8', 'An import not at the top of the file',
       'A module imported after code; at the top only a docstring, '
       'comments, other imports and names as __all__ may come first.',
       'weak', True),
      ('E501', 'PEP 8', 'A line too long',
       'A line longer than the line length of Code Style; PEP 8 itself '
       'asks for 79.', 'weak', True),
      ('E701', 'PEP 8', 'Several statements on one line, by a colon',
       "if x: y = 1 on one line instead of the body on a line of its "
       "own.", 'weak', True),
      ('E702', 'PEP 8', 'Several statements on one line, by a semicolon',
       "x = 1; y = 2 instead of a line for each.", 'weak', True),
      ('E703', 'PEP 8', 'A statement ended by a semicolon',
       "x = 1; with nothing after the semicolon.", 'weak', True),
      ('E704', 'PEP 8', 'A def on one line',
       "def f(x): return x on one line. Off by default, as in "
       'pycodestyle.', 'weak', False),
      ('E711', 'PEP 8', 'A comparison to None by == or !=',
       "x == None instead of x is None, which a class cannot fool.",
       'warning', True),
      ('E712', 'PEP 8', 'A comparison to True or False by == or !=',
       "if x == True: instead of if x: or if x is True:.", 'warning',
       True),
      ('E713', 'PEP 8', "'not x in y' instead of 'x not in y'",
       "if not name in names: reads better as if name not in names:.",
       'warning', True),
      ('E714', 'PEP 8', "'not x is y' instead of 'x is not y'",
       "if not x is None: reads better as if x is not None:.",
       'warning', True),
      ('E721', 'PEP 8', 'Types compared by == instead of isinstance()',
       "type(x) == int instead of isinstance(x, int), or 'is' when the "
       'exact type is meant.', 'warning', True),
      ('E722', 'PEP 8', "A bare 'except:'",
       "except: also catches KeyboardInterrupt and SystemExit; name what "
       'is caught, at least except Exception:.', 'warning', True),
      ('E731', 'PEP 8', 'A lambda given a name',
       "f = lambda x: 2 * x instead of def f(x): return 2 * x, which "
       'has a name in tracebacks.', 'weak', True),
      ('E741', 'PEP 8', "The name 'l', 'O' or 'I'",
       "A variable or argument named l, O or I, which some fonts do not "
       'tell from 1 and 0.', 'weak', True),
  )

  #  Fallback Variables

  #  Private Variables
  __entries_by_key__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getEntries(cls, group: Optional[str] = None) -> List[Entry]:
    """Gives the entries, of a group or of all, in their order."""
    return [entry for entry in cls.ENTRIES
            if group is None or entry[1] == group]

  @classmethod
  def getEntry(cls, key: str) -> Entry:
    """
    Gives the entry of a key.

    Raises
    ------

    KeyError
      There is no check of the key.
    """
    if cls.__entries_by_key__ is None:
      cls.__entries_by_key__ = {entry[0]: entry for entry in cls.ENTRIES}
    if key not in cls.__entries_by_key__:
      raise KeyError("There is no inspection '%s'." % key)
    return cls.__entries_by_key__[key]

  @classmethod
  def isOn(cls, chosen: Dict[str, str], key: str) -> bool:
    """
    Tells whether a check is made: as the settings choose, 'on' or
    'off', else as its entry says.

    Raises
    ------

    KeyError
      There is no check of the key.
    ValueError
      The settings choose something else than 'on' or 'off'.
    """
    default = cls.getEntry(key)[5]
    value = chosen.get(key, None)
    if value is None:
      return default
    if value not in ('on', 'off'):
      raise ValueError("The inspection '%s' is 'on' or 'off', not %r." % (
          key, value))
    return value == 'on'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
