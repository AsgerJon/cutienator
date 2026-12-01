"""WorktoyReader reads what the classes of a file of Python declare by
worktoy, the boxes, fields, aliases, members of enumerations and
overloads, and follows the types they name to the members of those, for
completion."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import builtins
import os
from typing import TYPE_CHECKING

from ._code_analysis import CodeAnalysis
from ._doc_finder import DocFinder
from ._signature_finder import SignatureFinder

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Sequence, Tuple

  Facts = Dict[str, Any]
  Candidate = Tuple[str, str, str]
  Found = Tuple[str, Any, Optional[str]]


class WorktoyReader:
  """
  The classes of a file of Python as worktoy declares them, read with
  'ast', nothing imported or run. 'readText' gives a dict of the file:
  'classes', each class by name, and 'imports', each name an import
  binds, as (module, name, level).

  A class is a dict: 'name', 'line' and 'end'; 'bases', as written;
  'kind', 'ezdata', 'keenum' or 'keeflags' for a class based on
  'EZData', 'KeeNum' or 'KeeFlags', or on a class of the file that is,
  else 'object'; 'members', each name the class binds with its kind,
  'method', 'attribute', 'class' or 'property', and its detail; and
  'fields', each name worktoy declares, a dict of its 'kind', the
  declaration, and its 'type', the type written:

  - 'AttriBox[Point](69, 420)', and 'FixBox', 'FastBox' and 'EZField'
    the same way, of the type in the brackets; 'AttriBox[THIS]' is of
    the class itself;
  - 'Field()', of the type its getter '@name.GET' gives;
  - 'Alias('width')', of the type of the field it names;
  - 'Kee[str]('red')', a member of an enumeration, of the enumeration;
  - in a class of 'EZData', a bare value, 'x = 0.0', of its type;
  - an annotation, 'x: Point', of the type it names.

  'findCandidates' completes after a dotted name with these: after
  'self.' the members of the class around the cursor, the fields with
  their declarations; after 'self.center.' the members of the type the
  box 'center' holds, wherever it is defined, through the imports; after
  the name of an enumeration its members, after a member what every
  member has; and after a field's name in the body of its class, as
  '@radius.', the decorators of the field.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _getName(node: Optional[ast.AST]) -> str:
    """Gives the last name of a name or an attribute, as 'AttriBox' for
    'desc.AttriBox'; '' for anything else."""
    if isinstance(node, ast.Name):
      return node.id
    if isinstance(node, ast.Attribute):
      return node.attr
    return ''

  @staticmethod
  def _getSlice(node: ast.Subscript) -> ast.AST:
    """Gives what the brackets of a subscript hold, also where Python
    3.8 wraps it."""
    inner = node.slice
    return getattr(inner, 'value', inner) if type(inner).__name__ == (
        'Index') else inner

  @staticmethod
  def _getEnd(node: ast.AST) -> int:
    """Gives the last line of a node, also where Python 3.7 does not
    tell it."""
    end = getattr(node, 'end_lineno', None)
    if end is not None:
      return end
    return max(getattr(child, 'lineno', 0) for child in ast.walk(node))

  @staticmethod
  def stripType(written: str) -> str:
    """Gives the class a type written names: 'Point' for 'Point',
    'Optional[Point]' and "'Point'"; 'list' for 'List[int]'."""
    text = written.strip().strip('\'"')
    for wrapper in ('Optional[', 'typing.Optional['):
      if text.startswith(wrapper) and text.endswith(']'):
        text = text[len(wrapper):-1]
    head = text.split('[')[0].strip()
    plain = {'List': 'list', 'Dict': 'dict', 'Set': 'set',
             'Tuple': 'tuple', 'FrozenSet': 'frozenset'}
    return plain.get(head.split('.')[-1], head)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  BOXES = ('AttriBox', 'FixBox', 'FastBox', 'EZField')
  KINDS = {'EZData': 'ezdata', 'KeeNum': 'keenum', 'KeeFlags': 'keeflags'}
  #  The decorators of a box and of a 'Field'.
  BOX_HOOKS = ('preGet', 'onGet', 'preSet', 'onSet', 'preDelete',
               'onDelete', 'setName')
  FIELD_HOOKS = ('GET', 'SET', 'DELETE')
  #  What every member of an enumeration has, and a member of flags too.
  MEMBER_NAMES = ('name', 'value', 'valueType', 'kee', 'owners')
  FLAG_NAMES = ('names', 'highs', 'lows', 'flags')
  #  The methods an 'EZData' class is given.
  EZ_METHODS = ('asDict', 'asTuple', 'replace')
  #  How many steps of bases and imports are followed.
  DEPTH = 6

  #  Fallback Variables

  #  Private Variables
  #  The facts of the last text read, and of each file by its time.
  __text_read__ = None
  __files_read__ = {}

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _readField(cls, value: ast.AST, ezdata: bool) -> Optional[Facts]:
    """Gives the field a value bound in a class body declares, or
    None."""
    if not isinstance(value, ast.Call):
      if ezdata and isinstance(value, ast.Constant) and (
          value.value is not None):
        return {'kind': 'EZField', 'type': type(value.value).__name__,
                'detail': DocFinder.formatNode(value)}
      return None
    function = value.func
    detail = DocFinder.formatNode(value)
    if isinstance(function, ast.Subscript):
      name = cls._getName(function.value)
      if name in cls.BOXES or name == 'Kee':
        return {'kind': name, 'type': DocFinder.formatNode(cls._getSlice(
            function)), 'detail': detail}
      return None
    name = cls._getName(function)
    if name == 'Field':
      return {'kind': 'Field', 'type': '', 'detail': detail}
    if name == 'Alias' and value.args and isinstance(
        value.args[0], ast.Constant) and isinstance(value.args[0].value,
                                                     str):
      return {'kind': 'Alias', 'type': '', 'detail': detail,
              'target': value.args[0].value}
    return None

  @classmethod
  def _readClass(cls, node: ast.ClassDef) -> Facts:
    """Gives the facts of one class, its kind not yet settled."""
    bases = [DocFinder.formatNode(base) for base in node.bases]
    kind = 'object'
    for base in node.bases:
      kind = cls.KINDS.get(cls._getName(base), kind)
    members, fields, getters = {}, {}, {}
    for item in node.body:
      if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
        decorators = [cls._getName(d.func if isinstance(d, ast.Call)
                                   else d) for d in item.decorator_list]
        for decorator in item.decorator_list:
          if isinstance(decorator, ast.Attribute) and (
              decorator.attr == 'GET') and item.returns is not None:
            getters[cls._getName(decorator.value)] = DocFinder.formatNode(
                item.returns)
        count = decorators.count('overload')
        shown = 'property' if 'property' in decorators else 'method'
        detail = CodeAnalysis.formatArguments(item.args).replace(
            '(self, ', '(').replace('(self)', '()').replace(
            '(cls, ', '(').replace('(cls)', '()')
        if count:
          old = members.get(item.name, ('method', '', 0))
          count += old[2] if len(old) > 2 else 0
          detail = '%d signatures' % count
        members[item.name] = (shown, detail, count)
        if item.name == '__init__' or shown == 'method':
          for inner in ast.walk(item):
            target = getattr(inner, 'targets', None) or [
                getattr(inner, 'target', None)]
            for one in target:
              if isinstance(one, ast.Attribute) and isinstance(
                  one.value, ast.Name) and one.value.id == 'self':
                members.setdefault(one.attr, ('attribute', '', 0))
      elif isinstance(item, ast.ClassDef):
        members[item.name] = ('class', '', 0)
      elif isinstance(item, (ast.Assign, ast.AnnAssign)):
        targets = item.targets if isinstance(item, ast.Assign) else [
            item.target]
        for target in targets:
          if not isinstance(target, ast.Name):
            continue
          field = None if item.value is None else cls._readField(
              item.value, kind == 'ezdata' and not target.id.startswith(
                  '__'))
          if field is None and isinstance(item, ast.AnnAssign):
            field = {'kind': 'annotated', 'detail': '', 'type': (
                DocFinder.formatNode(item.annotation))}
          if field is not None:
            field['line'] = item.lineno
            fields[target.id] = field
          members[target.id] = ('attribute', '' if field is None else (
              field['detail']), 0)
    for name, written in getters.items():
      if name in fields and fields[name]['kind'] == 'Field':
        fields[name]['type'] = written
    for name, field in fields.items():
      if field['kind'] == 'Alias' and field['target'] in fields:
        field['type'] = fields[field['target']]['type']
    return {'name': node.name, 'line': node.lineno, 'end': cls._getEnd(
        node), 'bases': bases, 'kind': kind, 'fields': fields,
            'members': {name: entry[:2] for name, entry in members.items()}}

  @classmethod
  def readTree(cls, tree: ast.Module) -> Facts:
    """Gives the classes and the imports of a tree, see the class."""
    classes, imports = {}, {}
    for node in ast.walk(tree):
      if isinstance(node, ast.ClassDef):
        classes.setdefault(node.name, cls._readClass(node))
      elif isinstance(node, ast.ImportFrom):
        for alias in node.names:
          imports[alias.asname or alias.name] = (
              node.module or '', alias.name, node.level)
      elif isinstance(node, ast.Import):
        for alias in node.names:
          imports[alias.asname or alias.name.split('.')[0]] = (
              alias.name if alias.asname else alias.name.split('.')[0],
              None, 0)
    for _ in range(cls.DEPTH):
      for facts in classes.values():
        if facts['kind'] == 'object':
          for base in facts['bases']:
            known = classes.get(base)
            if known is not None and known['kind'] != 'object':
              facts['kind'] = known['kind']
    return {'classes': classes, 'imports': imports}

  @classmethod
  def readText(cls, text: str) -> Optional[Facts]:
    """Gives the classes and imports of a text, see the class, the last
    kept; None where Python cannot read it."""
    held = cls.__text_read__
    if held is not None and held[0] == text:
      return held[1]
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return None
    facts = cls.readTree(tree)
    cls.__text_read__ = (text, facts)
    return facts

  @classmethod
  def readFile(cls, path: str) -> Optional[Facts]:
    """Gives the classes and imports of a file, kept until it changes;
    None where it cannot be read."""
    try:
      stamp = os.path.getmtime(path)
      held = cls.__files_read__.get(path)
      if held is not None and held[0] == stamp:
        return held[1]
      with open(path, 'rb') as file:
        tree = ast.parse(file.read().decode('utf-8', 'replace'))
    except (OSError, SyntaxError, ValueError):
      return None
    facts = cls.readTree(tree)
    cls.__files_read__[path] = (stamp, facts)
    return facts

  @classmethod
  def findClass(cls, name: str, facts: Facts, path: Optional[str],
                roots: Sequence[str], depth: int = DEPTH
                ) -> Optional[Tuple[Facts, Facts, Optional[str]]]:
    """Gives a class a file names, defined in it or imported into it,
    with the facts of the file defining it and its path; None where it
    is not found."""
    name = cls.stripType(name)
    if '.' in name:
      name = name.split('.')[-1]
    if name in facts['classes']:
      return facts['classes'][name], facts, path
    imported = facts['imports'].get(name)
    if imported is None or not depth:
      return None
    module, original, level = imported
    target = SignatureFinder.findModule(module, level, path, roots)
    if target is None or original is None:
      return None
    place = SignatureFinder.findPlace(target, original, roots)
    where = target if place is None else place[0]
    found = cls.readFile(where)
    if found is None:
      return None
    if original in found['classes']:
      return found['classes'][original], found, where
    return cls.findClass(original, found, where, roots, depth - 1)

  @classmethod
  def collectFields(cls, facts: Facts, module: Facts, path: Optional[str],
                    roots: Sequence[str], depth: int = DEPTH
                    ) -> Tuple[Dict[str, Facts], Dict[str, Tuple[str, str]]]:
    """Gives the fields and the members of a class, with those of its
    bases, found through the imports, the class's own winning."""
    fields, members = {}, {}
    if depth:
      for base in facts['bases']:
        found = cls.findClass(base, module, path, roots)
        if found is None:
          continue
        inherited = cls.collectFields(found[0], found[1], found[2], roots,
                                      depth - 1)
        fields.update(inherited[0])
        members.update(inherited[1])
    fields.update(facts['fields'])
    members.update(facts['members'])
    return fields, members

  @classmethod
  def _describe(cls, found: Found, roots: Sequence[str]
                ) -> List[Candidate]:
    """Gives the members of what a dotted name ended at: a class read
    from its file, a class of Python's own, or the members of an
    enumeration."""
    kind, value, path = found
    if kind == 'object':
      return [(name, 'attribute', '') for name in dir(value)]
    if kind == 'member':
      names = cls.MEMBER_NAMES + (cls.FLAG_NAMES if (
          value['kind'] == 'keeflags') else ())
      return [(name, 'attribute', 'of every member') for name in names]
    facts, module = value
    fields, members = cls.collectFields(facts, module, path, roots)
    out = {}
    for name, (shown, detail) in members.items():
      out[name] = (name, shown if shown != 'property' else 'attribute',
                   detail)
    for name, field in fields.items():
      detail = field['detail'] or field['type']
      if field['kind'] == 'Field' and field['type']:
        detail = 'Field: %s' % field['type']
      shown = 'variable' if field['kind'] == 'Kee' else 'attribute'
      out[name] = (name, shown, detail)
    if facts['kind'] == 'ezdata':
      for name in cls.EZ_METHODS:
        out.setdefault(name, (name, 'method', 'of EZData'))
    return list(out.values())

  @classmethod
  def _findType(cls, written: str, current: Tuple[Facts, Facts],
                path: Optional[str], roots: Sequence[str]
                ) -> Optional[Found]:
    """Gives what a type written in a class names: the class itself for
    'THIS', a class read from a file, or a class of Python's own."""
    stripped = cls.stripType(written)
    if stripped in ('THIS', current[0]['name']):
      return 'class', current, path
    found = cls.findClass(stripped, current[1], path, roots)
    if found is not None:
      return 'class', (found[0], found[1]), found[2]
    value = getattr(builtins, stripped, None)
    if isinstance(value, type):
      return 'object', value, None
    return None

  @classmethod
  def findCandidates(cls, text: str, path: Optional[str], line: int,
                     owner: str, roots: Sequence[str] = ()
                     ) -> Optional[List[Candidate]]:
    """Gives the names to complete after a dotted name at a line of a
    text, see the class; None where worktoy tells nothing of it, so
    that the completion goes on as before."""
    if not owner:
      return None
    module = cls.readText(text)
    if module is None:
      lines = text.split('\n')
      if 0 < line <= len(lines):
        written = lines[line - 1]
        indent = written[:len(written) - len(written.lstrip())]
        lines[line - 1] = indent + 'pass'
        module = cls.readText('\n'.join(lines))
    if module is None:
      return None
    head, *rest = owner.split('.')
    around = None
    for facts in module['classes'].values():
      if facts['line'] <= line <= facts['end'] and (
          around is None or facts['line'] > around['line']):
        around = facts
    if head in ('self', 'cls'):
      if around is None:
        return None
      found = ('class', (around, module), path)
    elif head in module['classes'] or head in module['imports']:
      located = cls.findClass(head, module, path, roots)
      if located is None or not rest and located[0]['kind'] not in (
          'keenum', 'keeflags', 'ezdata') and head not in module[
          'classes']:
        return None
      found = ('class', (located[0], located[1]), located[2])
    elif around is not None and not rest and head in cls.collectFields(
        around, module, path, roots)[0]:
      field = cls.collectFields(around, module, path, roots)[0][head]
      hooks = cls.BOX_HOOKS
      if field['kind'] == 'Field':
        hooks = cls.FIELD_HOOKS + cls.BOX_HOOKS
      return [(name, 'method', 'decorator of %s' % field['kind'])
              for name in hooks]
    else:
      return None
    for name in rest:
      if found[0] != 'class':
        return None
      facts, inner = found[1]
      fields = cls.collectFields(facts, inner, found[2], roots)[0]
      field = fields.get(name)
      if field is None:
        return None
      if field['kind'] == 'Kee':
        found = ('member', facts, found[2])
      elif field['type']:
        found = cls._findType(field['type'], (facts, inner), found[2],
                              roots)
        if found is None:
          return None
      else:
        return None
    return cls._describe(found, roots)
