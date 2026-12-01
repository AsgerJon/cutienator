"""CodeAnalysis is what CutiePy knows of a file of Python from its text
alone, without running it."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import builtins
import io
import re
import tokenize
import warnings
from typing import TYPE_CHECKING

from ._inspections import Inspections
from ._house_style import HouseStyle
from ._outline_entry import OutlineEntry
from ._pep8_checker import Pep8Checker
from ._problem import Problem
from ._python_checker import PythonChecker
from ._suppressions import Suppressions
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Set, Tuple

  from ._ide_settings import IdeSettings

  Place = Tuple[int, int]
  Imported = Tuple[str, Optional[str], int]


class CodeAnalysis:
  """
  What CutiePy knows of a file of Python from its text alone: the
  problems in it, its outline, the names it gives values to and where,
  what it imports, and the members of its classes. 'analyze' makes one
  with Python's own 'ast'. Code Python refuses gives one problem, an
  'ERROR' where Python says, and nothing else.

  The other problems are the inspections the profile of the settings
  turns on, each as bad as the profile says and with its options, see
  'Inspections': what a careful reader would point out, as an import
  never used, a local variable never read, an f-string without
  placeholders, a mutable default argument, code after a 'return', a
  name that hides a built-in, and every warning Python itself gives
  when it compiles the file; and the rules of PEP 8, see 'Pep8Checker',
  each shown with its code, as 'E302 Expected 2 blank lines, found 1';
  and the style of the house, see 'HouseStyle', to the width of Code
  Style. A problem a comment silences, '# noinspection' or '# noqa', is left
  out; see 'Suppressions'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findNameTokens(text: str, name: str) -> List[Place]:
    """
    Gives the line, from 1, and the column, in characters, of each name
    of a text that is the name, by Python's own 'tokenize', so names in
    strings and comments are not among them.

    Raises
    ------

    tokenize.TokenError
      The text does not end its brackets or strings.
    IndentationError
      The text is not indented as Python must be.
    """
    found = []
    reader = io.StringIO(text).readline
    for token in tokenize.generate_tokens(reader):
      if token.type == tokenize.NAME and token.string == name:
        found.append(token.start)
    return found

  @classmethod
  def analyze(cls, text: str, fileName: str = '<file>',
              settings: Optional[IdeSettings] = None,
              indentSize: Optional[int] = None) -> CodeAnalysis:
    """Gives what is known of a text of Python, named a file name. With
    settings, the inspections they turn on are made, PEP 8 among them,
    the indentation held to 'indentSize', the step the editor indents
    the file by, or else to the indent size of the settings; without,
    the inspections of the group 'Python' that are on by default."""
    analysis = cls()
    if settings is not None:
      analysis.__analysis_chosen__ = Inspections.findProfile(
          settings.get('inspectionProfiles'),
          settings.get('inspectionProfile'))
    analysis.__analysis_lines__ = text.split('\n')
    analysis.__analysis_file__ = fileName
    with warnings.catch_warnings(record=True) as caught:
      warnings.simplefilter('always')
      try:
        tree = ast.parse(text, fileName)
        compile(tree, fileName, 'exec', dont_inherit=True)
      except SyntaxError as error:
        analysis._noteRefusal(error)
        return analysis
      except ValueError as error:
        analysis._addProblem(1, 0, 1, Problem.ERROR, str(error))
        return analysis
    analysis.__analysis_parsed__ = True
    for warned in caught:
      if not analysis.isOn('compileWarning'):
        break
      line = getattr(warned, 'lineno', 1) or 1
      message = str(warned.message).split('\n')[0]
      analysis._addLineProblem(line, analysis.getSeverity(
          'compileWarning'), message, 'compileWarning')
    analysis._study(tree)
    for line, column, length, key, message in PythonChecker.check(
        text, tree, analysis.isOn, analysis.getOption):
      analysis._addProblem(line, column, length, analysis.getSeverity(key),
                           message, key)
    width = 79 if settings is None else settings.get('maxLineLength')
    for line, column, length, key, message in HouseStyle.check(
        text, tree, analysis.isOn, width):
      analysis._addProblem(line, column, length, analysis.getSeverity(key),
                           message, key)
    if settings is not None:
      size = indentSize or settings.get('indentSize')
      for line, column, length, code, message in Pep8Checker.check(
          text, tree, size, settings.get('maxLineLength')):
        if analysis.isOn(code):
          analysis._addProblem(line, column, length,
                               analysis.getSeverity(code),
                               '%s %s' % (code, message), code)
    suppressions = Suppressions.read(text, tree)
    analysis.__analysis_problems__ = [
        problem for problem in analysis.__analysis_problems__ or []
        if not suppressions.isSuppressed(problem)]
    return analysis

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __analysis_lines__ = None
  #  The profile of inspections of the settings; None without settings.
  __analysis_chosen__ = None
  __analysis_file__ = None
  __analysis_parsed__ = False
  __analysis_problems__ = None
  __analysis_outline__ = None
  __analysis_definitions__ = None
  __analysis_names__ = None
  __analysis_imports__ = None
  __analysis_classes__ = None
  __unused_imports__ = None
  __def_pattern__ = re.compile(r'(?:async\s+)?(?:def|class)\s+(\w+)')
  __type_comment__ = re.compile(r'#\s*type:\s*(?!ignore\b)(.+?)\s*$')

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isOn(self, key: str) -> bool:
    """Tells whether an inspection is made: as the settings choose, or,
    without settings, one of the group 'Python' that is on by default;
    see 'Inspections'."""
    if self.__analysis_chosen__ is None:
      entry = Inspections.getEntry(key)
      return entry[1] == 'Python' and entry[5]
    return Inspections.isOn(self.__analysis_chosen__, key)

  def getSeverity(self, key: str) -> str:
    """Gives how bad a problem an inspection finds is, as the profile
    of the settings says, else as the inspection has it."""
    return Inspections.getSeverity(self.__analysis_chosen__ or {}, key)

  def getOption(self, key: str, name: str) -> Any:
    """Gives an option of an inspection, as the profile of the settings
    says, else its default."""
    return Inspections.getOption(self.__analysis_chosen__ or {}, key,
                                 name)

  def isParsed(self) -> bool:
    """Tells whether Python took the text: when not, only the problem
    of where it refused is known."""
    return self.__analysis_parsed__

  def getProblems(self) -> List[Problem]:
    """Gives the problems, in the order of the text."""
    problems = self.__analysis_problems__ or []
    return sorted(problems, key=lambda p: (p.getLine(), p.getColumn()))

  def getOutline(self) -> List[OutlineEntry]:
    """Gives the classes, functions and names of the module, in the
    order of the text."""
    return list(self.__analysis_outline__ or ())

  def getDefinitions(self, name: str) -> List[Place]:
    """Gives where a name is given a value, the classes and functions
    first, each as its line and column."""
    return list((self.__analysis_definitions__ or {}).get(name, ()))

  def getNames(self) -> Dict[str, str]:
    """Gives each name given a value, with its kind: 'class',
    'function', 'variable', 'parameter' or 'module'."""
    return dict(self.__analysis_names__ or {})

  def getImports(self) -> Dict[str, Imported]:
    """Gives each name an import gives a value, with the module, the
    name taken from it or None, and how many dots lead the module."""
    return dict(self.__analysis_imports__ or {})

  def getClassMembers(self, name: str) -> Dict[str, str]:
    """Gives the methods and the attributes of a class of the file,
    those of 'self' too, with their kinds."""
    return dict((self.__analysis_classes__ or {}).get(name, {}))

  def getClassAt(self, line: int) -> Optional[str]:
    """Gives the name of the innermost class around a line, or None."""
    found = None
    for entry in self.getOutline():
      if entry.getKind() == OutlineEntry.CLASS and entry.contains(line):
        found = entry.getName()
    return found

  def getEntryAt(self, line: int) -> Optional[OutlineEntry]:
    """Gives the innermost entry of the outline around a line, or
    None."""
    found = None
    for entry in self.getOutline():
      if entry.contains(line) and entry.getKind() != entry.VARIABLE:
        found = entry
    return found

  def getUnusedImports(self) -> List[Dict[str, Any]]:
    """Gives each import with a name never used: its first and last
    line, its column, its module or None for a plain 'import', the dots
    before the module, its names as pairs of name and 'as' name, and the
    pairs never used."""
    return list(self.__unused_imports__ or ())

  def _getLine(self, line: int) -> str:
    """Gives the text of a line, from 1."""
    lines = self.__analysis_lines__
    return lines[line - 1] if 0 < line <= len(lines) else ''

  def _getColumn(self, node: ast.AST) -> int:
    """Gives the column of a node in characters."""
    return TextUnits.fromBytes(self._getLine(node.lineno), node.col_offset)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _addProblem(self, line: int, column: int, length: int,
                  severity: str, message: str,
                  key: Optional[str] = None) -> None:
    """Notes a problem, of the inspection of a key, or Python's own
    refusal without one."""
    if self.__analysis_problems__ is None:
      self.__analysis_problems__ = []
    self.__analysis_problems__.append(
        Problem(line, column, length, severity, message, key))

  def _addLineProblem(self, line: int, severity: str, message: str,
                      key: Optional[str] = None) -> None:
    """Notes a problem covering the text of a line."""
    text = self._getLine(line)
    start = len(text) - len(text.lstrip())
    self._addProblem(line, start, max(1, len(text.rstrip()) - start),
                     severity, message, key)

  def _addNodeProblem(self, node: ast.AST, severity: str,
                      message: str, key: Optional[str] = None) -> None:
    """Notes a problem covering a node, or its first line."""
    column = self._getColumn(node)
    end = getattr(node, 'end_lineno', None) or node.lineno
    if end == node.lineno and getattr(node, 'end_col_offset', None):
      text = self._getLine(node.lineno)
      length = TextUnits.fromBytes(text, node.end_col_offset) - column
    else:
      length = len(self._getLine(node.lineno).rstrip()) - column
    self._addProblem(node.lineno, column, max(1, length), severity, message,
                     key)

  def _addDefinition(self, name: str, line: int, column: int,
                     kind: str, first: bool = False) -> None:
    """Notes where a name is given a value, and of what kind."""
    if self.__analysis_definitions__ is None:
      self.__analysis_definitions__ = {}
      self.__analysis_names__ = {}
    places = self.__analysis_definitions__.setdefault(name, [])
    if first:
      places.insert(0, (line, column))
    else:
      places.append((line, column))
    names = self.__analysis_names__
    if name not in names or kind in ('class', 'function'):
      names[name] = kind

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

  def _noteRefusal(self, error: SyntaxError) -> None:
    """Notes where Python refused the text, and why."""
    line = error.lineno or 1
    text = self._getLine(line)
    column = max(0, (error.offset or 1) - 1)
    column = min(column, max(0, len(text) - 1))
    end = getattr(error, 'end_offset', None)
    length = 1
    if end and getattr(error, 'end_lineno', line) == line:
      length = max(1, end - 1 - column)
    self._addProblem(line, column, length, Problem.ERROR,
                     error.msg or 'invalid syntax')

  def _study(self, tree: ast.Module) -> None:
    """Gathers all that is known from the tree of the module."""
    self.__analysis_outline__ = []
    self.__analysis_imports__ = {}
    self.__analysis_classes__ = {}
    self.__unused_imports__ = []
    if self.__analysis_definitions__ is None:
      self.__analysis_definitions__ = {}
      self.__analysis_names__ = {}
    self._studyBody(tree.body, 0, None)
    used = self._findUsedNames(tree)
    specs = set()
    for node in ast.walk(tree):
      self._studyBinding(node)
      if isinstance(node, ast.FormattedValue) and node.format_spec:
        specs.add(id(node.format_spec))
    for node in ast.walk(tree):
      self._checkNode(node, specs)
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
          self.isOn('unusedLocal')):
        self._checkLocals(node)
    self._checkImports(tree, used)
    if self.isOn('shadowedBuiltin'):
      self._checkShadowing(tree)

  def _studyBody(self, body: List[ast.stmt], depth: int,
                 owner: Optional[str]) -> None:
    """Puts the classes, functions and names of a body in the outline;
    the members of a class in its record."""
    outline = self.__analysis_outline__
    for node in body:
      if isinstance(node, ast.ClassDef):
        column = self._findNameColumn(node)
        bases = ', '.join(self.formatExpression(b) for b in node.bases)
        outline.append(OutlineEntry(
            OutlineEntry.CLASS, node.name, node.lineno, self._getEnd(node),
            column, depth, '(%s)' % bases if bases else ''))
        self._addDefinition(node.name, node.lineno, column, 'class', True)
        self.__analysis_classes__.setdefault(node.name, {})
        if owner is not None:
          self.__analysis_classes__[owner][node.name] = 'class'
        self._studyBody(node.body, depth + 1, node.name)
        continue
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        column = self._findNameColumn(node)
        kind = OutlineEntry.METHOD
        if owner is None:
          kind = OutlineEntry.FUNCTION
        outline.append(OutlineEntry(
            kind, node.name, node.lineno, self._getEnd(node), column, depth,
            self.formatArguments(node.args)))
        self._addDefinition(node.name, node.lineno, column, 'function',
                            True)
        if owner is not None:
          self.__analysis_classes__[owner][node.name] = 'method'
          self._studySelf(node, owner)
        self._studyBody(node.body, depth + 1, None)
        continue
      if isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [
            node.target]
        for target in targets:
          for name in self._findTargetNames(target):
            if owner is not None:
              self.__analysis_classes__[owner][name.id] = 'attribute'
            elif depth == 0:
              outline.append(OutlineEntry(
                  OutlineEntry.VARIABLE, name.id, name.lineno,
                  name.lineno, self._getColumn(name), depth))
        continue
      if depth == 0 or owner is not None:
        for field in ('body', 'orelse', 'finalbody'):
          inner = getattr(node, field, None)
          if isinstance(inner, list) and inner and isinstance(
              inner[0], ast.stmt):
            self._studyBody(inner, depth, owner)
        for handler in getattr(node, 'handlers', ()):
          self._studyBody(handler.body, depth, owner)

  def _studySelf(self, function: ast.AST, owner: str) -> None:
    """Notes the attributes a method gives 'self'."""
    members = self.__analysis_classes__[owner]
    for node in ast.walk(function):
      if isinstance(node, ast.Attribute) and isinstance(
          node.ctx, ast.Store) and isinstance(node.value, ast.Name):
        if node.value.id == 'self' and node.attr not in members:
          members[node.attr] = 'attribute'

  def _studyBinding(self, node: ast.AST) -> None:
    """Notes the names a node gives values to."""
    if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
      self._addDefinition(node.id, node.lineno, self._getColumn(node),
                          'variable')
    elif isinstance(node, ast.arg):
      self._addDefinition(node.arg, node.lineno, self._getColumn(node),
                          'parameter')
    elif isinstance(node, ast.ExceptHandler) and node.name:
      self._addDefinition(node.name, node.lineno, self._getColumn(node),
                          'variable')
    elif isinstance(node, (ast.Import, ast.ImportFrom)):
      for alias in node.names:
        if alias.name == '*':
          continue
        bound = alias.asname or alias.name.split('.')[0]
        line, column = self._findAliasPlace(node, alias)
        self._addDefinition(bound, line, column, 'module')
        if isinstance(node, ast.Import):
          module = alias.name if alias.asname else bound
          self.__analysis_imports__[bound] = (module, None, 0)
        else:
          self.__analysis_imports__[bound] = (
              node.module or '', alias.name, node.level)

  def _findUsedNames(self, tree: ast.Module) -> Set[str]:
    """Gives every name read anywhere in the module, the names listed in
    '__all__', the names in annotations written as strings, and those
    in type comments, as '# type: Dict[str, int]', which PyCharm reads
    too."""
    used = set()
    for line in self.__analysis_lines__:
      found = self.__type_comment__.search(line)
      if found is not None:
        used.update(self._findNamesInText(found.group(1)))
    for node in ast.walk(tree):
      if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Store):
        used.add(node.id)
      elif isinstance(node, ast.Assign) and any(
          isinstance(t, ast.Name) and t.id == '__all__'
          for t in node.targets):
        if isinstance(node.value, (ast.List, ast.Tuple)):
          for element in node.value.elts:
            if isinstance(element, ast.Constant) and isinstance(
                element.value, str):
              used.add(element.value)
      for annotation in self._findAnnotations(node):
        for inner in ast.walk(annotation):
          if isinstance(inner, ast.Constant) and isinstance(
              inner.value, str):
            used.update(self._findNamesInText(inner.value))
    return used

  @staticmethod
  def _findAnnotations(node: ast.AST) -> List[ast.AST]:
    """Gives the annotations a node holds."""
    found = []
    if isinstance(node, ast.arg) and node.annotation is not None:
      found.append(node.annotation)
    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
      if node.returns is not None:
        found.append(node.returns)
    elif isinstance(node, ast.AnnAssign):
      found.append(node.annotation)
    return found

  @staticmethod
  def _findNamesInText(text: str) -> Set[str]:
    """Gives the names in an annotation written as a string."""
    try:
      tree = ast.parse(text, mode='eval')
    except SyntaxError:
      return set()
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}

  def _checkNode(self, node: ast.AST, specs: Set[int]) -> None:
    """Notes the problems a node has by itself; the comparisons to None
    and the bare 'except:' are rules of PEP 8, see 'Pep8Checker'."""
    if isinstance(node, ast.JoinedStr) and id(node) not in specs:
      if self.isOn('emptyFString') and not any(
          isinstance(value, ast.FormattedValue) for value in node.values):
        self._addNodeProblem(node, self.getSeverity('emptyFString'),
                             'This f-string has no placeholders',
                             'emptyFString')
    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
        self.isOn('mutableDefault')):
      defaults = list(node.args.defaults) + [
          d for d in node.args.kw_defaults if d is not None]
      for default in defaults:
        if isinstance(default, (ast.List, ast.Dict, ast.Set, ast.ListComp,
                                ast.DictComp, ast.SetComp)):
          self._addNodeProblem(default, self.getSeverity('mutableDefault'),
                               'A mutable default is shared by every call',
                               'mutableDefault')
    for field in ('body', 'orelse', 'finalbody'):
      body = getattr(node, field, None)
      if isinstance(body, list) and self.isOn('unreachable'):
        self._checkReach(body)

  def _checkReach(self, body: List[Any]) -> None:
    """Notes the first statement of a body after one that leaves it."""
    leaving = (ast.Return, ast.Raise, ast.Continue, ast.Break)
    for before, after in zip(body, body[1:]):
      if isinstance(before, leaving) and isinstance(after, ast.stmt):
        self._addLineProblem(after.lineno, self.getSeverity('unreachable'),
                             'This code is unreachable', 'unreachable')
        return

  def _checkLocals(self, function: ast.AST) -> None:
    """Notes the local variables of a function given a value by a plain
    assignment and never read."""
    declared, loaded, stored = set(), set(), {}
    scopes = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
              ast.Lambda)
    pending = list(function.body)
    while pending:
      node = pending.pop()
      if isinstance(node, (ast.Global, ast.Nonlocal)):
        declared.update(node.names)
      elif isinstance(node, (ast.Assign, ast.AnnAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else (
            [node.target] if node.value is not None else [])
        for target in targets:
          if isinstance(target, ast.Name):
            stored.setdefault(target.id, target)
      elif isinstance(node, ast.AugAssign) and isinstance(
          node.target, ast.Name):
        loaded.add(node.target.id)
      if isinstance(node, scopes):
        for inner in ast.walk(node):
          if isinstance(inner, ast.Name) and not isinstance(
              inner.ctx, ast.Store):
            loaded.add(inner.id)
        continue
      if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Store):
        loaded.add(node.id)
      pending.extend(ast.iter_child_nodes(node))
    ignored = re.compile(self.getOption('unusedLocal', 'ignoredPattern'))
    severity = self.getSeverity('unusedLocal')
    for name, target in stored.items():
      if name in loaded or name in declared or ignored.search(name):
        continue
      self._addNodeProblem(target, severity,
                           "Local variable '%s' is never read" % name,
                           'unusedLocal')

  def _checkShadowing(self, tree: ast.Module) -> None:
    """Notes each name that hides a built-in: a variable or a function
    or class at the top of the file or in a function, an argument, and
    an import; not an attribute or a method of a class."""
    hidden = {name for name in dir(builtins) if not name.startswith('_')}
    hidden -= {'copyright', 'credits', 'license', 'exit', 'quit'}
    hidden -= {name.strip() for name in self.getOption(
        'shadowedBuiltin', 'ignored').split(',')}
    inClasses = self.getOption('shadowedBuiltin', 'inClass')
    severity = self.getSeverity('shadowedBuiltin')
    pending = [(node, False) for node in tree.body]
    while pending:
      node, inClass = pending.pop()
      if isinstance(node, ast.ClassDef):
        if (inClasses or not inClass) and node.name in hidden:
          self._addProblem(node.lineno, self._findNameColumn(node),
                           len(node.name), severity,
                           "'%s' hides the built-in" % node.name,
                           'shadowedBuiltin')
        pending.extend((child, True) for child in node.body)
        continue
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        if (inClasses or not inClass) and node.name in hidden:
          self._addProblem(node.lineno, self._findNameColumn(node),
                           len(node.name), severity,
                           "'%s' hides the built-in" % node.name,
                           'shadowedBuiltin')
        arguments = node.args
        for arg in (arguments.posonlyargs + arguments.args
                    + arguments.kwonlyargs + [arguments.vararg,
                                              arguments.kwarg]):
          if arg is not None and arg.arg in hidden:
            self._addNodeProblem(arg, severity,
                                 "'%s' hides the built-in" % arg.arg,
                                 'shadowedBuiltin')
        pending.extend((child, False) for child in node.body)
        continue
      if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
        if (inClasses or not inClass) and node.id in hidden:
          self._addNodeProblem(node, severity,
                               "'%s' hides the built-in" % node.id,
                               'shadowedBuiltin')
      elif isinstance(node, (ast.Import, ast.ImportFrom)):
        for alias in node.names:
          bound = alias.asname or alias.name.split('.')[0]
          if bound in hidden:
            line, column = self._findAliasPlace(node, alias)
            self._addProblem(line, column, len(bound), severity,
                             "'%s' hides the built-in" % bound,
                             'shadowedBuiltin')
      pending.extend((child, inClass) for child in ast.iter_child_nodes(
          node) if not isinstance(child, (ast.Lambda,)))

  def _checkImports(self, tree: ast.Module, used: Set[str]) -> None:
    """Notes each name imported and never used, and the imports that
    hold them, except in a file '__init__.py', which imports to give,
    unless the option of the inspection says so; the imports of such a
    file are never taken out, see 'getUnusedImports'."""
    inInit = self.__analysis_file__.endswith('__init__.py')
    if inInit and not (self.isOn('unusedImport') and self.getOption(
        'unusedImport', 'inInit')):
      return
    for node in ast.walk(tree):
      if not isinstance(node, (ast.Import, ast.ImportFrom)):
        continue
      if isinstance(node, ast.ImportFrom) and node.module == '__future__':
        continue
      pairs, unused = [], []
      for alias in node.names:
        pairs.append((alias.name, alias.asname))
        if alias.name == '*':
          continue
        bound = alias.asname or alias.name.split('.')[0]
        if bound in used:
          continue
        unused.append((alias.name, alias.asname))
        if not self.isOn('unusedImport'):
          continue
        line, column = self._findAliasPlace(node, alias)
        self._addProblem(line, column, len(alias.asname or alias.name),
                         self.getSeverity('unusedImport'),
                         "Unused import '%s'" % bound, 'unusedImport')
      if unused and not inInit:
        self.__unused_imports__.append({
            'first': node.lineno, 'last': self._getEnd(node),
            'column': self._getColumn(node),
            'module': node.module or '' if isinstance(
                node, ast.ImportFrom) else None,
            'level': getattr(node, 'level', 0) or 0,
            'names': pairs, 'unused': unused})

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

  def _getEnd(self, node: ast.AST) -> int:
    """Gives the last line of a node."""
    return getattr(node, 'end_lineno', None) or node.lineno

  def _findNameColumn(self, node: ast.AST) -> int:
    """Gives the column of the name of a class or a function."""
    text = self._getLine(node.lineno)
    match = self.__def_pattern__.search(text, self._getColumn(node))
    return match.start(1) if match else self._getColumn(node)

  def _findAliasPlace(self, node: ast.AST, alias: ast.alias) -> Place:
    """Gives the line and column of a name an import gives."""
    if getattr(alias, 'lineno', None):
      return alias.lineno, self._getColumn(alias)
    wanted = (alias.asname or alias.name).split('.')[0]
    for line in range(node.lineno, self._getEnd(node) + 1):
      match = re.search(r'\b%s\b' % re.escape(wanted), self._getLine(line))
      if match and (line > node.lineno or match.start() > 0):
        return line, match.start()
    return node.lineno, self._getColumn(node)

  @staticmethod
  def _findTargetNames(target: ast.AST) -> List[ast.Name]:
    """Gives the plain names an assignment target gives values to."""
    if isinstance(target, ast.Name):
      return [target]
    if isinstance(target, (ast.Tuple, ast.List)):
      found = []
      for element in target.elts:
        found.extend(CodeAnalysis._findTargetNames(element))
      return found
    return []

  @staticmethod
  def formatExpression(node: ast.AST) -> str:
    """Gives the text of a short expression, as a base of a class."""
    if isinstance(node, ast.Name):
      return node.id
    if isinstance(node, ast.Attribute):
      return '%s.%s' % (CodeAnalysis.formatExpression(node.value),
                        node.attr)
    return '...'

  @staticmethod
  def formatArguments(arguments: ast.arguments) -> str:
    """Gives the arguments of a function as a short text, the defaults
    left out."""
    words = []
    plain = list(getattr(arguments, 'posonlyargs', ())) + list(
        arguments.args)
    first = len(plain) - len(arguments.defaults)
    for index, argument in enumerate(plain):
      words.append(argument.arg + ('=...' if index >= first else ''))
    if arguments.vararg is not None:
      words.append('*' + arguments.vararg.arg)
    elif arguments.kwonlyargs:
      words.append('*')
    for argument, default in zip(arguments.kwonlyargs,
                                 arguments.kw_defaults):
      words.append(argument.arg + ('=...' if default is not None else ''))
    if arguments.kwarg is not None:
      words.append('**' + arguments.kwarg.arg)
    return '(%s)' % ', '.join(words)
