"""HouseStyleFixes gives the fixes Alt+Enter offers for what 'HouseStyle'
finds, writes a docstring from a signature, and rewraps a docstring to
the width of Code Style."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import re
import textwrap
from typing import TYPE_CHECKING

from ._house_style import HouseStyle
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Set, Tuple

  from ._problem import Problem

  Fix = Tuple[str, Callable[[], str]]
  Place = Tuple[str, Optional[str]]


class HouseStyleFixes:
  """
  The fixes of the inspections of the group 'House Style', and of a
  missing docstring, each a title and a function that gives the whole
  text after the fix, as 'QuickFixes' gives them:

  - futureAnnotations: the import put after the docstring of the module
    and the comments under it;
  - emDash: the dash, and the spaces around it, made a comma and a
    space, here or in the whole file;
  - oneLineDocstring: the docstring on one line;
  - unionOperator: 'X | None' as 'Optional[X]', 'X | Y' as 'Union[X,
    Y]', the names imported from 'typing' where the file does not yet;
  - sectionBanners: the members of the class arranged under the banners
    of the house, see 'arrangeSections', where that cannot change what
    the class is;
  - missingDocstring: a docstring written from the signature, in the
    style of NumPy, its words for the user to fill in.

  'rewrapDocstring' rewraps the paragraphs of the docstring at a line
  to a width, for Code > Rewrap Docstring.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getIndent(line: str) -> str:
    """Gives the spaces a line begins with."""
    return line[:len(line) - len(line.lstrip())]

  @staticmethod
  def _findStart(node: ast.AST) -> int:
    """Gives the first line of a statement, its decorators included."""
    decorators = getattr(node, 'decorator_list', [])
    return min([node.lineno] + [item.lineno for item in decorators])

  @staticmethod
  def _getDecoratorNames(node: ast.AST) -> Set[str]:
    """Gives the last name of each decorator, as 'setter' for
    '@value.setter'."""
    found = set()
    for item in getattr(node, 'decorator_list', []):
      if isinstance(item, ast.Call):
        item = item.func
      if isinstance(item, ast.Name):
        found.add(item.id)
      elif isinstance(item, ast.Attribute):
        found.add(item.attr)
    return found

  @staticmethod
  def writeBanner(title: str, indent: str, width: int) -> List[str]:
    """Gives the three lines of a section banner of a title, at an
    indentation, as wide as the width allows; the '#' after the title
    stands on the grid of the lines around it."""
    border = indent + '#' + ' #' * ((width - len(indent) - 1) // 2)
    column = len('#  ' + title) + 2
    column += column % 2
    head = (indent + '#  ' + title).ljust(len(indent) + column)
    return [border, head + border[len(indent) + column:], border]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  BORDER_LINE = re.compile(r'^\s*#( #)+\s*$')
  FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
  MEMBERS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
             ast.Assign, ast.AnnAssign, ast.Pass)
  SECTION_LINE = re.compile(r'^(Parameters|Returns|Raises|Yields|Notes|'
                            r'Examples|See Also|Attributes|Warns)\s*$')
  FIELD_LINE = re.compile(r'^\*{0,2}\w[\w, *]*\s:\s')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _fixFuture(cls, text: str, tree: ast.Module, lines: List[str],
                 problem: Problem, width: int) -> List[Fix]:
    """futureAnnotations: the import after the docstring and its
    comments."""
    docstring = HouseStyle.getDocstring(tree)
    at = docstring.end_lineno if docstring is not None else 0
    while at < len(lines) and lines[at].startswith('#'):
      at += 1
    made = lines[:at] + ['from __future__ import annotations']
    rest = lines[at:]
    if rest and rest[0].strip():
      made.append('')
    return [('Add the Future Import of Annotations',
             lambda: '\n'.join(made + rest))]

  @classmethod
  def _fixDash(cls, text: str, tree: ast.Module, lines: List[str],
               problem: Problem, width: int) -> List[Fix]:
    """emDash: a comma and a space where the dash and its spaces are."""
    number, column = problem.getLine(), problem.getColumn()
    line = lines[number - 1]
    if line[column:column + 1] != HouseStyle.EM_DASH:
      return []
    made = list(lines)
    made[number - 1] = '%s, %s' % (line[:column].rstrip(),
                                   line[column + 1:].lstrip())
    everywhere = re.sub(r'[ \t]*%s[ \t]*' % HouseStyle.EM_DASH, ', ', text)
    return [('Replace the Em-Dash With a Comma', lambda: '\n'.join(made)),
            ('Replace Every Em-Dash of the File With a Comma',
             lambda: everywhere)]

  @classmethod
  def _findDocstringAt(cls, tree: ast.Module,
                       line: int) -> Optional[ast.Expr]:
    """Gives the docstring that begins at a line, or None."""
    for node in ast.walk(tree):
      if isinstance(node, (ast.Module, ast.ClassDef, *cls.FUNCTIONS)):
        docstring = HouseStyle.getDocstring(node)
        if docstring is not None and docstring.lineno == line:
          return docstring
    return None

  @classmethod
  def _fixOneLine(cls, text: str, tree: ast.Module, lines: List[str],
                  problem: Problem, width: int) -> List[Fix]:
    """oneLineDocstring: the docstring on one line."""
    docstring = cls._findDocstringAt(tree, problem.getLine())
    if docstring is None:
      return []
    made = HouseStyle.findOneLine(lines, docstring, width)
    if made is None:
      return []
    held = lines[:docstring.lineno - 1] + [made] + lines[
        docstring.end_lineno:]
    return [('Put the Docstring on One Line', lambda: '\n'.join(held))]

  @classmethod
  def _flatten(cls, node: ast.AST) -> List[ast.AST]:
    """Gives the operands of 'X | Y | Z', left to right."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
      return cls._flatten(node.left) + cls._flatten(node.right)
    return [node]

  @classmethod
  def _fixUnion(cls, text: str, tree: ast.Module, lines: List[str],
                problem: Problem, width: int) -> List[Fix]:
    """unionOperator: 'Optional[X]' or 'Union[X, Y]', and the names
    imported."""
    number = problem.getLine()
    found = None
    for node in ast.walk(tree):
      if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr) and (
          node.lineno == number == node.end_lineno) and TextUnits.fromBytes(
          lines[number - 1], node.col_offset) == problem.getColumn():
        found = node
        break
    if found is None:
      return []
    operands = cls._flatten(found)
    others = [ast.get_source_segment(text, item) for item in operands
              if not (isinstance(item, ast.Constant) and item.value is None)]
    if not others:
      return []
    names = set()
    written = others[0] if len(others) == 1 else 'Union[%s]' % ', '.join(
        others)
    if len(others) > 1:
      names.add('Union')
    if len(others) < len(operands):
      written = 'Optional[%s]' % written
      names.add('Optional')
    line = lines[number - 1]
    start = TextUnits.fromBytes(line, found.col_offset)
    end = TextUnits.fromBytes(line, found.end_col_offset)
    made = list(lines)
    made[number - 1] = line[:start] + written + line[end:]
    made = cls._addTypingNames(made, tree, names, width)
    return [("Write '%s'" % written, lambda: '\n'.join(made))]

  @classmethod
  def _addTypingNames(cls, lines: List[str], tree: ast.Module,
                      names: Set[str], width: int) -> List[str]:
    """Gives the lines with the names imported from 'typing': added to
    its first import of one line, or on a line of their own under it
    when that would pass the width, or after the future import where
    the file imports nothing from 'typing'."""
    imports = [node for node in ast.walk(tree)
               if isinstance(node, ast.ImportFrom) and (
                   node.module == 'typing') and node.level == 0]
    have = {alias.asname or alias.name for node in imports
            for alias in node.names}
    missing = sorted(names - have)
    if not missing:
      return lines
    for node in imports:
      if node.lineno != node.end_lineno or ';' in lines[node.lineno - 1]:
        continue
      line = lines[node.lineno - 1]
      indent = cls._getIndent(line)
      words = sorted([ast.unparse(alias) if hasattr(ast, 'unparse') else (
          alias.name) for alias in node.names] + missing)
      joined = '%sfrom typing import %s' % (indent, ', '.join(words))
      made = list(lines)
      if len(joined) <= width:
        made[node.lineno - 1] = joined
      else:
        made.insert(node.lineno, '%sfrom typing import %s' % (
            indent, ', '.join(missing)))
      return made
    at = 0
    for node in tree.body:
      if isinstance(node, ast.ImportFrom) and node.module == '__future__':
        at = node.end_lineno
    made = list(lines)
    made.insert(at, 'from typing import %s' % ', '.join(missing))
    return made

  @classmethod
  def _place(cls, node: ast.stmt) -> Place:
    """Gives the section of the house a member of a class goes under,
    and for one of NAMESPACE the part of it; 'pass', kept only in a
    class of nothing else, under PUBLIC METHODS."""
    if isinstance(node, ast.Pass):
      return 'PUBLIC METHODS', None
    if isinstance(node, (ast.Assign, ast.AnnAssign, ast.ClassDef)):
      if isinstance(node, ast.ClassDef):
        return 'NAMESPACE', 'Class Variables'
      targets = node.targets if isinstance(node, ast.Assign) else [
          node.target]
      name = targets[0].id if isinstance(targets[0], ast.Name) else ''
      if len(name) > 4 and name.startswith('__') and name.endswith('__'):
        if 'fallback' in name:
          return 'NAMESPACE', 'Fallback Variables'
        return 'NAMESPACE', 'Private Variables'
      if name and name.upper() == name:
        return 'NAMESPACE', 'Class Variables'
      return 'NAMESPACE', 'Public Variables'
    decorators = cls._getDecoratorNames(node)
    name = node.name
    if 'staticmethod' in decorators:
      return 'STATIC METHODS', None
    if name in ('__init__', '__new__'):
      return 'CONSTRUCTORS', None
    if name.startswith('__') and name.endswith('__'):
      return 'PARENT METHODS', None
    if 'setter' in decorators or re.match(r'set([A-Z_]|$)', name):
      return 'SETTERS', None
    if 'property' in decorators or re.match(r'(get|is|has)([A-Z_]|$)',
                                            name):
      return 'GETTERS', None
    if name.startswith('_'):
      return 'DOMAIN SPECIFIC', None
    return 'PUBLIC METHODS', None

  @staticmethod
  def _findBound(node: ast.stmt) -> Set[str]:
    """Gives the names a member of a class binds in the class."""
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                         ast.ClassDef)):
      return {node.name}
    targets = node.targets if isinstance(node, ast.Assign) else [
        getattr(node, 'target', None)]
    found = set()
    for target in targets:
      for item in ast.walk(target) if target is not None else []:
        if isinstance(item, ast.Name):
          found.add(item.id)
    return found

  @staticmethod
  def _findLoads(node: ast.stmt, hinted: bool) -> Set[str]:
    """Gives the names a member of a class reads as the class is made:
    in its value, decorators, defaults and bases, and in its hints where
    they are evaluated."""
    held = []
    if isinstance(node, (ast.Assign, ast.AnnAssign)):
      held.append(node.value)
      if hinted and isinstance(node, ast.AnnAssign):
        held.append(node.annotation)
    elif isinstance(node, ast.ClassDef):
      held += node.decorator_list + node.bases + [
          keyword.value for keyword in node.keywords]
    elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
      held += node.decorator_list + node.args.defaults + [
          item for item in node.args.kw_defaults if item is not None]
      if hinted:
        arguments = node.args
        for arg in (arguments.posonlyargs + arguments.args
                    + arguments.kwonlyargs
                    + [arguments.vararg, arguments.kwarg]):
          if arg is not None and arg.annotation is not None:
            held.append(arg.annotation)
        held.append(node.returns)
    found = set()
    for item in held:
      for inner in ast.walk(item) if item is not None else []:
        if isinstance(inner, ast.Name):
          found.add(inner.id)
    return found

  @classmethod
  def _isSafe(cls, members: List[ast.stmt], order: List[int],
              hinted: bool) -> bool:
    """Tells whether members of a class put in a new order, by index,
    make the same class: each name a member reads as the class is made
    has the same members binding it before it, and members binding the
    same name keep their order."""
    where = {index: place for place, index in enumerate(order)}
    bound = [cls._findBound(member) for member in members]
    for index, member in enumerate(members):
      for name in cls._findLoads(member, hinted):
        before = {other for other in range(len(members))
                  if name in bound[other] and other < index}
        after = {other for other in range(len(members))
                 if name in bound[other] and where[other] < where[index]}
        if before != after:
          return False
    for one in range(len(members)):
      for two in range(one + 1, len(members)):
        if bound[one] & bound[two] and where[one] > where[two]:
          return False
    return True

  @classmethod
  def arrangeSections(cls, text: str, tree: ast.Module,
                      node: ast.ClassDef, width: int) -> Optional[str]:
    """
    Gives the text with the members of a class arranged under the
    section banners of the house, 'HouseStyle.BANNERS', every section
    written even when empty, as the house keeps them: a member of the
    class body, with the comments above it, goes under the section its
    kind and name give it, see '_place', in the order it had; banners,
    their borders and the labels of NAMESPACE that were there are
    written anew.

    None where the class holds a statement other than a definition, an
    assignment and 'pass', shares a line with another, where its values
    would change their order among themselves, as those of an
    enumeration, or where the new order could change what the class is,
    see '_isSafe'.
    """
    lines = text.split('\n')
    docstring = HouseStyle.getDocstring(node)
    members = list(node.body[1:] if docstring is not None else node.body)
    if not members and docstring is None:
      return None
    if any(not isinstance(member, cls.MEMBERS) for member in members):
      return None
    header = max([node.lineno] + [item.end_lineno for item in (
        node.bases + [keyword.value for keyword in node.keywords])])
    top = docstring.end_lineno if docstring is not None else header
    first = members[0] if members else docstring
    if cls._findStart(first) <= header and first is not docstring:
      return None
    if docstring is not None and docstring.lineno <= header:
      return None
    indent = cls._getIndent(lines[cls._findStart(first) - 1])
    blocks, previous = [], top
    for member in members:
      start = cls._findStart(member)
      if start <= previous:
        return None
      kept = [line for line in lines[previous:start - 1]
              if line.strip().startswith('#') and not (
                  HouseStyle.isBanner(line) or cls.BORDER_LINE.match(line)
                  or HouseStyle.LABEL_LINE.match(line))]
      blocks.append(kept + lines[start - 1:member.end_lineno])
      previous = member.end_lineno
    if lines[previous - 1].rstrip().endswith(';'):
      return None
    places = [cls._place(member) for member in members]
    keys = [(HouseStyle.BANNERS.index(section), HouseStyle.VARIABLES.index(
        part) if part else 0) for section, part in places]
    passes = [index for index, member in enumerate(members)
              if isinstance(member, ast.Pass)]
    keepPass = len(passes) == len(members) and docstring is None
    order = sorted((index for index in range(len(members))
                    if keepPass or index not in passes),
                   key=lambda index: (keys[index], index))
    named = [keys[index] for index in range(len(members))
             if places[index][0] == 'NAMESPACE']
    if named != sorted(named):
      #  The values of a class keep their order among themselves: that
      #  of an enumeration, as a 'CuteFlags', is what it is.
      return None
    hinted = not any(
        isinstance(item, ast.ImportFrom) and item.module == '__future__'
        and any(alias.name == 'annotations' for alias in item.names)
        for item in tree.body)
    if not cls._isSafe(members, order + [
        index for index in range(len(members)) if index not in order],
                       hinted):
      return None
    written = []
    for title in HouseStyle.BANNERS:
      written += [''] + cls.writeBanner(title, indent, width)
      chosen = [index for index in order if places[index][0] == title]
      if title == 'NAMESPACE':
        for part in HouseStyle.VARIABLES:
          written += ['', '%s#  %s' % (indent, part)]
          for index in chosen:
            if places[index][1] == part:
              written += blocks[index]
        continue
      for index in chosen:
        written += [''] + blocks[index]
    made = lines[:top] + written + lines[previous:]
    return '\n'.join(made)

  @classmethod
  def _fixBanners(cls, text: str, tree: ast.Module, lines: List[str],
                  problem: Problem, width: int) -> List[Fix]:
    """sectionBanners: the members arranged under the banners."""
    for node in ast.walk(tree):
      if isinstance(node, ast.ClassDef) and node.lineno == (
          problem.getLine()):
        made = cls.arrangeSections(text, tree, node, width)
        if made is None:
          return []
        return [('Arrange the Members Under the Section Banners',
                 lambda: made)]
    return []

  @classmethod
  def writeDocstring(cls, text: str, node: ast.AST, indent: str,
                     method: bool) -> List[str]:
    """
    Gives the lines of a docstring for a function or class, in the style
    of NumPy, its words for the user to fill in: one line for a class
    and for a function that takes and gives nothing; else a line to say
    what it does, then 'Parameters', each parameter with its hint, not
    the instance or class of a method, and 'Returns' with the hint of
    the return, where it gives anything.
    """
    if isinstance(node, ast.ClassDef):
      return ['%s"""What \'%s\' is."""' % (indent, node.name)]
    arguments = node.args
    given = arguments.posonlyargs + arguments.args
    if method and given and 'staticmethod' not in (
        cls._getDecoratorNames(node)):
      given = given[1:]
    rows = []
    for arg, star in ([(arg, '') for arg in given]
                      + [(arguments.vararg, '*')]
                      + [(arg, '') for arg in arguments.kwonlyargs]
                      + [(arguments.kwarg, '**')]):
      if arg is None:
        continue
      hint = ast.get_source_segment(text, arg.annotation) if (
          arg.annotation is not None) else ''
      rows.append(('%s%s : %s' % (star, arg.arg, hint)).rstrip(' :'))
    returns = ast.get_source_segment(text, node.returns) if (
        node.returns is not None) else ''
    if returns == 'None':
      returns = ''
    summary = "What '%s' does." % node.name
    if not rows and not returns:
      return ['%s"""%s"""' % (indent, summary)]
    made = [indent + '"""', indent + summary]
    if rows:
      made += ['', indent + 'Parameters', indent + '----------', '']
      for row in rows:
        name = row.split(' : ')[0].lstrip('*')
        made += [indent + row, "%s  What '%s' is." % (indent, name)]
    if returns:
      made += ['', indent + 'Returns', indent + '-------', '',
               indent + returns, indent + '  What it gives.']
    return made + [indent + '"""']

  @classmethod
  def _fixDocstring(cls, text: str, tree: ast.Module, lines: List[str],
                    problem: Problem, width: int) -> List[Fix]:
    """missingDocstring: a docstring written from the signature, where
    there is none."""
    parents = {}
    for node in ast.walk(tree):
      for child in ast.iter_child_nodes(node):
        parents[id(child)] = node
    for node in ast.walk(tree):
      if not isinstance(node, (ast.ClassDef, *cls.FUNCTIONS)) or (
          node.lineno != problem.getLine()):
        continue
      if HouseStyle.getDocstring(node) is not None:
        return []
      first = node.body[0]
      start = cls._findStart(first)
      if start <= node.lineno or first.lineno <= node.lineno:
        return []
      indent = cls._getIndent(lines[start - 1])
      method = isinstance(parents.get(id(node)), ast.ClassDef)
      written = cls.writeDocstring(text, node, indent, method)
      made = lines[:start - 1] + written + lines[start - 1:]
      return [('Write a Docstring From the Signature',
               lambda: '\n'.join(made))]
    return []

  @classmethod
  def _wrapParagraph(cls, held: List[str], indent: str, width: int,
                     first: str = '', last: str = '') -> List[str]:
    """Gives the lines of a paragraph wrapped to a width, at an
    indentation; a bullet, '- ' or '* ', hangs under its words; the
    first line begins with 'first' and the last ends with 'last'."""
    words = ' '.join(line.strip() for line in held)
    hanging = ''
    if re.match(r'[-*] ', words):
      hanging = '  '
    wrapper = textwrap.TextWrapper(
        width=width - len(last), initial_indent=indent + first,
        subsequent_indent=indent + hanging, break_long_words=False,
        break_on_hyphens=False)
    made = wrapper.wrap(words)
    if not made:
      return [indent + first + last]
    if len(made[-1]) + len(last) > width:
      return made + [indent + hanging + last.lstrip()] if last else made
    made[-1] += last
    return made

  @classmethod
  def rewrapDocstring(cls, text: str, line: int,
                      width: int) -> Optional[str]:
    """
    Gives the text with the docstring at a line rewrapped to a width:
    each paragraph, lines of one indentation between blank lines, its
    words filled again; a bullet, '- ' or '* ', begins a paragraph and
    hangs under its words; the heading of a section, its line of dashes
    and a line naming a parameter, as 'name : str', stay as they are.
    The quotes stay where they were: on lines of their own, or with the
    words. None where no docstring in triple double quotes holds the
    line.
    """
    try:
      tree = ast.parse(text)
    except SyntaxError:
      return None
    lines = text.split('\n')
    found = None
    for node in ast.walk(tree):
      if isinstance(node, (ast.Module, ast.ClassDef, *cls.FUNCTIONS)):
        docstring = HouseStyle.getDocstring(node)
        if docstring is not None and (
            docstring.lineno <= line <= docstring.end_lineno):
          found = docstring
    if found is None:
      return None
    source = lines[found.lineno - 1:found.end_lineno]
    indent = cls._getIndent(source[0])
    held = '\n'.join(source)[len(indent):]
    if not (held.startswith('"""') and held.endswith('"""')) or len(
        held) < 6:
      return None
    inner = held[3:-3].split('\n')
    openAlone, closeAlone = not inner[0].strip(), (
        len(inner) > 1 and not inner[-1].strip())
    body = inner[1:] if openAlone else inner
    if closeAlone:
      body = body[:-1]
    if not openAlone:
      body[0] = indent + body[0]
    groups, current = [], []

    def close() -> None:
      """Ends the paragraph being gathered."""
      if current:
        groups.append(('words', list(current)))
        current.clear()

    for index, row in enumerate(body):
      stripped = row.strip()
      nextRow = body[index + 1].strip() if index + 1 < len(body) else ''
      rowIndent = cls._getIndent(row)
      if not stripped:
        close()
        groups.append(('keep', ['']))
      elif re.match(r'^-{3,}$', stripped) or (
          nextRow and re.match(r'^-{3,}$', nextRow)) or (
          cls.FIELD_LINE.match(stripped) and len(rowIndent) == len(indent)):
        close()
        groups.append(('keep', [row.rstrip()]))
      elif re.match(r'[-*] ', stripped) or (
          current and cls._getIndent(current[0]) != rowIndent and not (
              re.match(r'[-*] ', current[0].strip())
              and len(rowIndent) == len(cls._getIndent(current[0])) + 2)):
        close()
        current.append(row)
      else:
        current.append(row)
    close()
    made = []
    for number, (kind, rows) in enumerate(groups):
      isFirst, isLast = number == 0, number == len(groups) - 1
      first = '"""' if isFirst and not openAlone else ''
      last = '"""' if isLast and not closeAlone else ''
      if kind == 'keep':
        made += [(first and indent + first + rows[0].strip()) or rows[0]]
        if last:
          made[-1] += last
        continue
      made += cls._wrapParagraph(rows, cls._getIndent(rows[0]), width,
                                 first, last)
    if openAlone:
      made = [indent + '"""'] + made
    if closeAlone:
      made = made + [indent + '"""']
    result = lines[:found.lineno - 1] + made + lines[found.end_lineno:]
    return '\n'.join(result)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findFixes(cls, text: str, tree: ast.Module, problem: Problem,
                width: int) -> List[Fix]:
    """Gives the fixes of a problem of the house, or of a missing
    docstring, in a text Python took, to a width; none for another."""
    finders = {
        'futureAnnotations': cls._fixFuture, 'emDash': cls._fixDash,
        'oneLineDocstring': cls._fixOneLine,
        'unionOperator': cls._fixUnion, 'sectionBanners': cls._fixBanners,
        'missingDocstring': cls._fixDocstring,
    }  # type: Dict[str, Callable[..., List[Fix]]]
    finder = finders.get(problem.getKey() or '')
    if finder is None:
      return []
    return finder(text, tree, text.split('\n'), problem, width)
