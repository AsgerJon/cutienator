"""Inspections lists what CutiePy checks in a file of Python, each
check with a name, what it means, how bad it is and its options, and
reads the profiles of the inspections the user keeps."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Entry = Tuple[str, str, str, str, str, bool]
  Option = Tuple[Any, ...]
  Profile = Dict[str, Dict[str, Any]]


class Inspections:
  """
  Every check CutiePy makes of a file of Python beside Python's own
  refusal, which is always shown: the checks of a careful reader, in
  the group 'Python', and the rules of PEP 8, the style guide of
  Python, in the group 'PEP 8', each by its code as pycodestyle and
  PyCharm give it, as 'E302', with a title and an explanation, so
  nobody has to look a code up.

  An entry is (key, group, title, explanation, severity, on): the key
  is the code of a rule of PEP 8, or a name for the others; the
  severity one of 'SEVERITIES', as PyCharm names them in 'NAMES':
  'error', 'warning', 'weak', a weak warning, or 'info', no
  highlighting, the problem only listed; 'on' whether the check is
  made. An inspection may have options, see 'OPTIONS'.

  A profile holds what the user changed of the inspections, as
  PyCharm's profiles do: by key, a dict of what differs from the entry,
  'on' a bool, 'severity' one of 'SEVERITIES', 'options' a dict of the
  options that differ. The settings keep the profiles by name, in
  'IdeSettings' as 'inspectionProfiles', and the name of the one in
  use as 'inspectionProfile'; 'Default' always is one, all as CutiePy
  has it until the user changes it. 'checkProfiles' refuses a profile
  that names what is not, and 'changeProfile' gives a profile changed,
  keeping only what differs.

  Two rules of PEP 8 follow the settings of Code Style: E111, the size
  of a step of indentation, and E501, the length of a line.

  A comment suppresses an inspection by its key or by the name PyCharm
  gives it, see 'PYCHARM', one name of PyCharm's standing for every
  inspection of CutiePy that PyCharm's covers, as
  'PyUnresolvedReferences' for both unresolved names and unused
  imports: 'PyPep8' every rule of PEP 8 at once, 'PyPep8Naming' every
  rule of its naming, 'All' every inspection; see 'findKeys' and
  'Suppressions'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  GROUPS = ('Python', 'PEP 8', 'PEP 8 Naming', 'House Style')
  SEVERITIES = ('error', 'warning', 'weak', 'info')
  NAMES = {'error': 'Error', 'warning': 'Warning', 'weak': 'Weak Warning',
           'info': 'No Highlighting'}
  DEFAULT = 'Default'
  #  The names PyCharm suppresses the inspections of the group 'Python'
  #  by, where it has the same inspection, the one it writes first;
  #  'PyPep8' stands for every rule of PEP 8, 'All' for everything.
  PYCHARM = {
      'unusedImport': ('PyUnresolvedReferences', 'PyUnusedImports'),
      'unusedLocal': ('PyUnusedLocal',),
      'mutableDefault': ('PyDefaultArgument',),
      'unreachable': ('PyUnreachableCode',),
      'shadowedBuiltin': ('PyShadowingBuiltins',),
      'unresolvedReference': ('PyUnresolvedReferences',),
      'unusedParameter': ('PyUnusedLocal',),
      'redeclared': ('PyRedeclaration',),
      'statementEffect': ('PyStatementEffect',),
      'broadException': ('PyBroadException',),
      'methodMayBeStatic': ('PyMethodMayBeStatic',),
      'attributeOutsideInit': ('PyAttributeOutsideInit',),
      'protectedMember': ('PyProtectedMember',),
      'missingSuperInit': ('PyMissingConstructor',),
      'signatureMismatch': ('PyMethodOverriding',),
      'wrongCallArguments': ('PyArgumentList',),
      'unboundLocal': ('PyUnboundLocalVariable',),
      'notAwaited': ('PyAsyncCall',),
      'missingDocstring': ('PyMissingOrEmptyDocstring',),
      'redundantParentheses': ('PyRedundantParentheses',),
      'augmentedAssignment': ('PyAugmentAssignment',),
      'dictLiteral': ('PyDictCreation',),
      'listLiteral': ('PyListCreation',),
      'comparisonChain': ('PyChainedComparisons',),
      'unnecessaryBackslash': ('PyUnnecessaryBackslash',),
      'missingTypeHint': ('PyMissingTypeHints',),
      'singleQuotedDocstring': ('PySingleQuotedDocstring',),
      'shadowingNames': ('PyShadowingNames',),
      'methodParameters': ('PyMethodParameters',),
      'globalUndefined': ('PyGlobalUndefined',),
      'tupleBalance': ('PyTupleAssignmentBalance',),
      'stringFormat': ('PyStringFormat',),
      'exceptOrder': ('PyExceptClausesOrder',),
  }
  PEP8_NAME = 'PyPep8'
  NAMING_NAME = 'PyPep8Naming'
  ALL_NAMES = ('All', 'ALL')
  #  The options of the inspections that have any, by key: each (name,
  #  label, default), a bool, a text or a number; a number has its
  #  least and most after the default. A text whose name ends in
  #  'Pattern' is a regular expression.
  OPTIONS = {
      'unusedImport': (
          ('inInit', "Also in a file '__init__.py'", False),),
      'unusedLocal': (
          ('ignoredPattern', 'Names left alone, a regular expression',
           '^_'),),
      'shadowedBuiltin': (
          ('ignored', 'Built-ins left alone, by commas', ''),
          ('inClass', 'Also attributes and methods of a class', False)),
      'unresolvedReference': (
          ('ignored', 'Names left alone, by commas', ''),),
      'unusedParameter': (
          ('ignoredPattern', 'Names left alone, a regular expression',
           '^_'),
          ('inMethods', 'Also in methods', False)),
      'methodMayBeStatic': (
          ('inSubclasses', 'Also in a class with a base', False),),
      'missingDocstring': (
          ('private', "Also names beginning with '_'", False),
          ('dunder', 'Also magic methods, as __init__', False)),
      'missingTypeHint': (
          ('returns', 'Also the type of the return', True),),
      'shadowingNames': (
          ('ignoredPattern', 'Names left alone, a regular expression',
           '^_'),),
      'N802': (
          ('ignored', 'Names left alone, by commas',
           'setUp, tearDown, setUpClass, tearDownClass'),),
  }
  ENTRIES = (
      ('compileWarning', 'Python', 'Warnings of Python itself',
       "What Python warns of as it compiles the file, as an invalid "
       "escape in a string: '\\d' where '\\\\d' or r'\\d' is meant.",
       'warning', True),
      ('unusedImport', 'Python', 'An import never used',
       'A name imported and never read in the file; not in a file '
       "'__init__.py', which imports to give names on, unless the "
       'option says so.', 'weak', True),
      ('unusedLocal', 'Python', 'A local variable never read',
       'A variable of a function given a value and never read; a name '
       "the option matches, by default one beginning with '_', is left "
       'alone.', 'weak', True),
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
       "as 'list', 'id' or 'type', which then cannot be reached there; "
       'an attribute or method of a class only when the option says '
       'so.', 'weak', True),
      ('unresolvedReference', 'Python', 'An unresolved reference',
       'A name read that nothing in its scopes gives a value to, and no '
       "built-in; every name resolves in a module with 'import *'.",
       'error', True),
      ('unusedParameter', 'Python', 'A parameter never read',
       'A parameter its function never reads; not in a function that only '
       'stands in, as one raising NotImplementedError. Off by default, as '
       'a method often takes what its base takes.', 'weak', False),
      ('redeclared', 'Python', 'A name defined again before it is used',
       'A function or class defined a second time in the same body with '
       'nothing reading the first; not one with a decorator, as a '
       'property setter or an overload.', 'warning', True),
      ('statementEffect', 'Python', 'A statement with no effect',
       'An expression standing as a statement that calls nothing, as '
       "'x == 1' where 'x = 1' was meant.", 'warning', True),
      ('broadException', 'Python', 'A too broad exception clause',
       "'except Exception:' that does not raise again, and so hides "
       'every error.', 'weak', True),
      ('methodMayBeStatic', 'Python', 'A method that may be static',
       'A method that never uses its instance, of a class without a base, '
       'since an override is made as its base wants.', 'weak', True),
      ('attributeOutsideInit', 'Python',
       'An instance attribute defined outside __init__',
       'self.x given its first value in a method other than __init__, '
       'and not in the class body either.', 'weak', True),
      ('protectedMember', 'Python', 'Access to a protected member',
       "obj._x of a class or a module, from outside the class that "
       "makes it; not self._x, cls._x or super()._x.", 'weak', True),
      ('missingSuperInit', 'Python',
       'A call to __init__ of the super class missed',
       "__init__ of a class with a base that never calls the base's "
       '__init__.', 'warning', True),
      ('signatureMismatch', 'Python',
       'A method that does not match the one it overrides',
       'A method taking fewer arguments, or needing more, than the method '
       'of the same name of a base class of the same file.', 'weak', True),
      ('wrongCallArguments', 'Python', 'Incorrect call arguments',
       'A call of a function of the same file with too many or too few '
       'arguments, or a keyword it does not take.', 'warning', True),
      ('unboundLocal', 'Python', 'A local variable read before assignment',
       'A variable of a function read before the function gives it a '
       'value, which raises UnboundLocalError.', 'warning', True),
      ('notAwaited', 'Python', 'A coroutine not awaited',
       'A coroutine of the same file called as a statement without '
       "'await', which runs nothing.", 'warning', True),
      ('missingDocstring', 'Python', 'A missing or empty docstring',
       'A module, class or function without a docstring, or with an '
       'empty one; public ones only unless the options say otherwise. '
       'Off by default.', 'weak', False),
      ('redundantParentheses', 'Python', 'Redundant parentheses',
       "if (x):, while (x): or return (x), where the parentheses do "
       'nothing.', 'weak', True),
      ('augmentedAssignment', 'Python',
       'An assignment that may be augmented',
       "x = x + 1, which reads as x += 1. Off by default.", 'weak', False),
      ('dictLiteral', 'Python', 'A dictionary made a key at a time',
       "d = {} followed by d['a'] = 1, which a literal writes at once.",
       'weak', True),
      ('listLiteral', 'Python', 'A list made an item at a time',
       'items = [] followed by items.append(1), which a literal writes at '
       'once.', 'weak', True),
      ('comparisonChain', 'Python', 'A comparison that may be chained',
       "a < b and b < c, which reads as a < b < c.", 'weak', True),
      ('unnecessaryBackslash', 'Python', 'An unnecessary backslash',
       'A backslash at the end of a line inside brackets, which go on to '
       'the next line by themselves.', 'weak', True),
      ('missingTypeHint', 'Python', 'A missing type hint',
       'A parameter of a function, not self or cls, without a type hint, '
       'and with the option a function without the type of its return. '
       'Off by default.', 'weak', False),
      ('singleQuotedDocstring', 'Python',
       'A docstring not in triple double quotes',
       'A docstring in single quotes, where PEP 257 writes triple '
       'double quotes.', 'weak', True),
      ('shadowingNames', 'Python', 'A name that shadows one of the module',
       'A parameter or local variable named as a function, class or '
       'variable of the module, which it then cannot reach.', 'weak',
       True),
      ('methodParameters', 'Python', 'A method with a wrong first parameter',
       "A method without a first parameter, or one not named 'self', "
       "'cls' for a class method or __new__.", 'warning', True),
      ('globalUndefined', 'Python', 'A global undefined at the module',
       "global x of a name the module never gives a value.", 'weak', True),
      ('tupleBalance', 'Python', 'Unbalanced tuple assignment',
       'a, b = 1, 2, 3: more or fewer values than names, which raises '
       'ValueError.', 'warning', True),
      ('stringFormat', 'Python', 'A format string and its arguments',
       "'%s %s' % (x,) or '{} {}'.format(x): more or fewer arguments than "
       'the string has places.', 'warning', True),
      ('returnInInit', 'Python', 'A value returned from __init__',
       '__init__ returning anything but None, which raises TypeError.',
       'warning', True),
      ('exceptOrder', 'Python', 'Bad order of except clauses',
       "except Exception: before except ValueError:, which then never "
       'catches.', 'warning', True),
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
      ('N801', 'PEP 8 Naming', 'A class name not in CapWords',
       "class my_thing: instead of class MyThing:.", 'weak', True),
      ('N802', 'PEP 8 Naming', 'A function name not lowercase',
       'def getValue(): instead of def get_value():. Off by default, for '
       'code written in camelCase.', 'weak', False),
      ('N803', 'PEP 8 Naming', 'An argument name not lowercase',
       'def f(myValue): instead of def f(my_value):. Off by default.',
       'weak', False),
      ('N806', 'PEP 8 Naming', 'A variable in a function not lowercase',
       'myValue = 1 in a function instead of my_value = 1. Off by '
       'default.', 'weak', False),
      ('futureAnnotations', 'House Style',
       "No 'from __future__ import annotations'",
       'A file with code that does not begin with the future import of '
       'annotations, which lets every hint be written as Python 3.7 '
       'reads it. Off by default; on in the profile House Style.',
       'weak', False),
      ('oneClassPerFile', 'House Style', 'More than one class in a file',
       'A class of a file beside its first: the house keeps one class to '
       'a file. Alt+Enter moves it to a file of its own. Off by '
       'default.', 'weak', False),
      ('emDash', 'House Style', 'An em-dash',
       'The long dash, in code, a comment or a text, which the house '
       'never writes. Off by default.', 'weak', False),
      ('sectionBanners', 'House Style', 'A class without section banners',
       "A class with no section banner in it, as '#  GETTERS  # # #'; "
       'Alt+Enter arranges its members under the banners of the house. '
       'Off by default.', 'weak', False),
      ('singleWordDunder', 'House Style',
       'A private name of one word in double underscores',
       "'__value__' as a name of a class or of its instances, which "
       "Python gives no meaning: the house names them in two or more "
       "words, as '__value_kept__'. Off by default.", 'weak', False),
      ('oneLineDocstring', 'House Style',
       'A docstring over several lines that fits on one',
       'A docstring of one paragraph whose words fit on one line of the '
       'width of Code Style, with its indentation and quotes. Off by '
       'default.', 'weak', False),
      ('unionOperator', 'House Style', "'X | Y' in a hint",
       "A hint as 'int | None', which Python 3.7 cannot read even with "
       "the future import where it is evaluated: 'Optional[int]', and "
       "'Union[X, Y]'. Off by default.", 'weak', False),
  )
  #  The profile House Style: the inspections of the group House Style
  #  on, and the type hints of every parameter and return asked for.
  HOUSE = 'House Style'
  HOUSE_PROFILE = {
      'futureAnnotations': {'on': True}, 'oneClassPerFile': {'on': True},
      'emDash': {'on': True}, 'sectionBanners': {'on': True},
      'singleWordDunder': {'on': True}, 'oneLineDocstring': {'on': True},
      'unionOperator': {'on': True}, 'missingTypeHint': {'on': True},
      'missingDocstring': {'on': True},
  }

  #  Fallback Variables

  #  Private Variables
  __entries_by_key__ = None
  __names_by_pycharm__ = None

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
  def getSuppressName(cls, key: str) -> str:
    """
    Gives the name a comment suppresses an inspection by, as PyCharm
    writes it where it has the inspection: 'PyPep8' for a rule of PEP 8,
    else the key.

    Raises
    ------

    KeyError
      There is no inspection of the key.
    """
    group = cls.getEntry(key)[1]
    if group == 'PEP 8':
      return cls.PEP8_NAME
    if group == 'PEP 8 Naming':
      return cls.NAMING_NAME
    return cls.PYCHARM.get(key, (key,))[0]

  @classmethod
  def findKeys(cls, name: str) -> Optional[frozenset]:
    """Gives the keys of the inspections a name in a comment suppresses:
    None for 'All', every rule of PEP 8 for 'PyPep8', the one of a key
    or of a name of PyCharm's, and none for a name of another
    inspection, as one of PyCharm's CutiePy does not make."""
    if name in cls.ALL_NAMES:
      return None
    if name == cls.PEP8_NAME:
      return frozenset(entry[0] for entry in cls.getEntries('PEP 8'))
    if name == cls.NAMING_NAME:
      return frozenset(entry[0] for entry in cls.getEntries(
          'PEP 8 Naming'))
    if cls.__names_by_pycharm__ is None:
      found = {}
      for key, names in cls.PYCHARM.items():
        for written in names:
          found.setdefault(written, set()).add(key)
      cls.__names_by_pycharm__ = {
          written: frozenset(keys) for written, keys in found.items()}
    if name in cls.__names_by_pycharm__:
      return cls.__names_by_pycharm__[name]
    try:
      cls.getEntry(name)
    except KeyError:
      return frozenset()
    return frozenset((name,))

  @classmethod
  def getOptions(cls, key: str) -> Tuple[Option, ...]:
    """
    Gives the options of an inspection, none for most.

    Raises
    ------

    KeyError
      There is no inspection of the key.
    """
    cls.getEntry(key)
    return cls.OPTIONS.get(key, ())

  @classmethod
  def getOptionSpec(cls, key: str, name: str) -> Option:
    """
    Gives an option of an inspection: its name, label and default, and
    for a number its least and most.

    Raises
    ------

    KeyError
      There is no such inspection, or it has no such option.
    """
    for option in cls.getOptions(key):
      if option[0] == name:
        return option
    raise KeyError("The inspection '%s' has no option '%s'." % (key, name))

  @classmethod
  def isOn(cls, profile: Profile, key: str) -> bool:
    """
    Tells whether an inspection is made in a profile.

    Raises
    ------

    KeyError
      There is no inspection of the key.
    """
    default = cls.getEntry(key)[5]
    return profile.get(key, {}).get('on', default)

  @classmethod
  def getSeverity(cls, profile: Profile, key: str) -> str:
    """
    Gives how bad a problem an inspection finds is in a profile.

    Raises
    ------

    KeyError
      There is no inspection of the key.
    """
    default = cls.getEntry(key)[4]
    return profile.get(key, {}).get('severity', default)

  @classmethod
  def getOption(cls, profile: Profile, key: str, name: str) -> Any:
    """
    Gives the value of an option of an inspection in a profile.

    Raises
    ------

    KeyError
      There is no such inspection, or it has no such option.
    """
    default = cls.getOptionSpec(key, name)[2]
    return profile.get(key, {}).get('options', {}).get(name, default)

  @classmethod
  def isChanged(cls, profile: Profile, key: str) -> bool:
    """Tells whether a profile changes anything of an inspection."""
    cls.getEntry(key)
    return bool(profile.get(key))

  @classmethod
  def findProfile(cls, profiles: Dict[str, Profile], name: str
                  ) -> Profile:
    """
    Gives a profile of the settings by its name, 'Default' as CutiePy
    has it when the user never changed it.

    Raises
    ------

    KeyError
      There is no profile of the name.
    """
    if name in profiles:
      return copy.deepcopy(profiles[name])
    if name == cls.DEFAULT:
      return {}
    raise KeyError("There is no profile of inspections '%s'." % name)

  @classmethod
  def checkProfiles(cls, profiles: Any) -> Dict[str, Profile]:
    """
    Gives the profiles of the settings, as a copy, when each holds only
    what can be changed of the inspections, and what differs.

    Raises
    ------

    ValueError
      The profiles name an inspection or an option there is not, a
      severity there is not, a value of the wrong type, a regular
      expression Python refuses, or a value that differs from nothing.
    """
    if not isinstance(profiles, dict):
      raise ValueError('The profiles of inspections are a dict, not %r.'
                       % (profiles,))
    for name, profile in profiles.items():
      where = "the profile of inspections '%s'" % name
      if not isinstance(name, str) or not name.strip():
        raise ValueError('A profile of inspections is named by a text, '
                         'not %r.' % (name,))
      if not isinstance(profile, dict):
        raise ValueError('%s is a dict, not %r.' % (where, profile))
      for key, changed in profile.items():
        try:
          entry = cls.getEntry(key)
        except KeyError as refusal:
          raise ValueError('%s: %s' % (where, refusal.args[0]))
        cls._checkChanged(where, entry, changed)
    return copy.deepcopy(profiles)

  @classmethod
  def _checkChanged(cls, where: str, entry: Entry, changed: Any) -> None:
    """
    Checks what a profile changes of one inspection.

    Raises
    ------

    ValueError
      See 'checkProfiles'.
    """
    key = entry[0]
    if not isinstance(changed, dict) or not changed:
      raise ValueError('%s changes %s by a dict that is not empty, not %r.'
                       % (where, key, changed))
    for field, value in changed.items():
      if field == 'on':
        if not isinstance(value, bool) or value == entry[5]:
          raise ValueError("%s: 'on' of %s is the bool that differs from "
                           '%r, not %r.' % (where, key, entry[5], value))
      elif field == 'severity':
        if value not in cls.SEVERITIES or value == entry[4]:
          raise ValueError("%s: the severity of %s is one of %s other than "
                           '%r, not %r.' % (where, key, ', '.join(
                               cls.SEVERITIES), entry[4], value))
      elif field == 'options':
        if not isinstance(value, dict) or not value:
          raise ValueError('%s: the options of %s are a dict that is not '
                           'empty, not %r.' % (where, key, value))
        for name, given in value.items():
          try:
            option = cls.getOptionSpec(key, name)
          except KeyError as refusal:
            raise ValueError('%s: %s' % (where, refusal.args[0]))
          cls.checkOption(option, given, '%s, %s' % (where, key))
          if given == option[2]:
            raise ValueError("%s: the option '%s' of %s is its default."
                             % (where, name, key))
      else:
        raise ValueError("%s changes '%s' of %s, which is none of 'on', "
                         "'severity' and 'options'." % (where, field, key))

  @staticmethod
  def checkOption(option: Option, value: Any, where: str) -> None:
    """
    Checks a value of an option.

    Raises
    ------

    ValueError
      The value is not of the type of the default, is a number out of
      bounds, or is a regular expression Python refuses.
    """
    name, default = option[0], option[2]
    if type(value) is not type(default):
      raise ValueError("%s: the option '%s' takes a %s, not %r." % (
          where, name, type(default).__name__, value))
    if isinstance(default, int) and not isinstance(default, bool):
      least, most = option[3], option[4]
      if not least <= value <= most:
        raise ValueError("%s: the option '%s' is from %d to %d, not %d."
                         % (where, name, least, most, value))
    if name.endswith('Pattern'):
      try:
        re.compile(value)
      except re.error as refusal:
        raise ValueError("%s: the option '%s' is no regular expression: "
                         '%s' % (where, name, refusal))

  @classmethod
  def changeProfile(cls, profile: Profile, key: str, field: str,
                    value: Any, option: Optional[str] = None) -> Profile:
    """
    Gives a profile changed: of an inspection, 'on' or 'severity' set,
    or with 'options' an option by its name; a value that is the
    inspection's own takes the change out, so the profile holds only
    what differs.

    Raises
    ------

    KeyError
      There is no such inspection or option.
    ValueError
      The field is none of the three, or the value one the field does
      not take.
    """
    entry = cls.getEntry(key)
    made = copy.deepcopy(profile)
    changed = made.setdefault(key, {})
    if field == 'on' or field == 'severity':
      default = entry[5] if field == 'on' else entry[4]
      if field == 'on' and not isinstance(value, bool):
        raise ValueError("'on' of %s is a bool, not %r." % (key, value))
      if field == 'severity' and value not in cls.SEVERITIES:
        raise ValueError('The severity of %s is one of %s, not %r.' % (
            key, ', '.join(cls.SEVERITIES), value))
      if value == default:
        changed.pop(field, None)
      else:
        changed[field] = value
    elif field == 'options':
      spec = cls.getOptionSpec(key, option)
      cls.checkOption(spec, value, key)
      options = changed.setdefault('options', {})
      if value == spec[2]:
        options.pop(option, None)
      else:
        options[option] = value
      if not options:
        changed.pop('options')
    else:
      raise ValueError("A profile changes 'on', 'severity' or 'options' "
                       'of an inspection, not %r.' % (field,))
    if not changed:
      made.pop(key)
    return made

  @classmethod
  def resetProfile(cls, profile: Profile, key: str) -> Profile:
    """Gives a profile with nothing of an inspection changed."""
    cls.getEntry(key)
    made = copy.deepcopy(profile)
    made.pop(key, None)
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
