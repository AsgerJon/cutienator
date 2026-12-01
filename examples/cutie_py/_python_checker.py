"""PythonChecker finds what a careful reader of Python points out beyond
the first checks of 'CodeAnalysis', as PyCharm's inspections do, from
the text and Python's own tree."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import builtins
import io
import re
import string
import tokenize
from typing import TYPE_CHECKING

from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Set, Tuple

  Finding = Tuple[int, int, int, str, str]
  IsOn = Callable[[str], bool]
  GetOption = Callable[[str, str], Any]
  Chain = List[Tuple[ast.AST, Set[str]]]


class PythonChecker:
  """
  The inspections of the group 'Python' and of 'PEP 8 Naming' that
  'CodeAnalysis' does not make itself, each by its key, as
  'Inspections' lists them: what a name refers to, how a class and its
  methods are made, what a statement does, and how a call fits what it
  calls. 'check' gives each finding as (line, column, length, key,
  message), the line from 1 and the columns in characters, for the
  inspections 'isOn' says are made, with the options 'getOption' gives.

  The names are resolved as Python resolves them, by the scopes of the
  module, its functions, classes and comprehensions, then the built-ins;
  a module with 'from x import *' resolves every name. A call is checked
  against a function of the same file only, and a method against a base
  class of the same file only, since nothing else is read.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _isTrivial(body: List[ast.stmt]) -> bool:
    """Tells whether a body only stands in for one: a docstring, 'pass',
    '...', or raising NotImplementedError."""
    for statement in body:
      if isinstance(statement, ast.Pass):
        continue
      if isinstance(statement, ast.Expr) and isinstance(
          statement.value, ast.Constant) and (
          isinstance(statement.value.value, str)
          or statement.value.value is Ellipsis):
        continue
      if isinstance(statement, ast.Raise):
        raised = statement.exc
        if isinstance(raised, ast.Call):
          raised = raised.func
        if isinstance(raised, ast.Name) and raised.id == (
            'NotImplementedError'):
          continue
      return False
    return True

  @staticmethod
  def _getDocstring(node: ast.AST) -> Optional[ast.Constant]:
    """Gives the docstring of a module, class or function, or None."""
    body = getattr(node, 'body', None)
    if body and isinstance(body[0], ast.Expr) and isinstance(
        body[0].value, ast.Constant) and isinstance(
        body[0].value.value, str):
      return body[0].value
    return None

  @staticmethod
  def _getDecoratorNames(node: ast.AST) -> Set[str]:
    """Gives the last names of the decorators of a node, as
    'staticmethod' or 'setter'."""
    names = set()
    for decorator in getattr(node, 'decorator_list', ()):
      if isinstance(decorator, ast.Call):
        decorator = decorator.func
      if isinstance(decorator, ast.Name):
        names.add(decorator.id)
      elif isinstance(decorator, ast.Attribute):
        names.add(decorator.attr)
    return names

  @staticmethod
  def _getParameters(arguments: ast.arguments) -> List[ast.arg]:
    """Gives every parameter of a function, in order."""
    return [*arguments.posonlyargs, *arguments.args,
            *([arguments.vararg] if arguments.vararg else []),
            *arguments.kwonlyargs,
            *([arguments.kwarg] if arguments.kwarg else [])]

  @staticmethod
  def _findLoads(node: ast.AST) -> Set[str]:
    """Gives every name read inside a node, its inner scopes too."""
    return {inner.id for inner in ast.walk(node)
            if isinstance(inner, ast.Name) and not isinstance(
                inner.ctx, ast.Store)}

  @staticmethod
  def _isMethod(node: ast.AST, parents: Dict[int, ast.AST]) -> bool:
    """Tells whether a function stands in the body of a class."""
    return isinstance(parents.get(id(node)), ast.ClassDef)

  @staticmethod
  def _hasCall(node: ast.AST) -> bool:
    """Tells whether anything inside a node may do something: a call, an
    await, a yield or a name given a value."""
    return any(isinstance(inner, (ast.Call, ast.Await, ast.Yield,
                                  ast.YieldFrom, ast.NamedExpr))
               for inner in ast.walk(node))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda,
            ast.ClassDef, ast.ListComp, ast.SetComp, ast.DictComp,
            ast.GeneratorExp)
  COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp,
                    ast.GeneratorExp)
  FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)
  #  The names every module has without making them.
  MODULE_NAMES = frozenset((
      '__name__', '__file__', '__doc__', '__builtins__', '__spec__',
      '__loader__', '__package__', '__path__', '__annotations__',
      '__class__', '__module__', '__qualname__', '__dict__'))
  BUILTIN_NAMES = frozenset(dir(builtins))
  #  The bodies a statement may stand in.
  BODIES = ('body', 'orelse', 'finalbody')

  #  Fallback Variables

  #  Private Variables
  #  The text, its lines and tree, the functions telling what is on and
  #  the options, what is found, the parent of each node by its id, and
  #  the names each scope binds, by the scope's id.
  __checker_lines__ = None
  __checker_text__ = None
  __checker_tree__ = None
  __checker_on__ = None
  __checker_option__ = None
  __checker_found__ = None
  __checker_parents__ = None
  #  Every node of the tree, walked once, and the own nodes of each scope
  #  by its id, see '_ownNodes'.
  __checker_nodes__ = None
  __own_nodes__ = None
  __scope_names__ = None
  #  The members of each class, and the ids of the statements of the body
  #  of each scope, by the id of the class or scope, worked out once.
  __class_members__ = None
  __body_ids__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, text: str, tree: ast.Module, isOn: IsOn,
               getOption: GetOption) -> None:
    """A checker of a text, as the tree Python made of it."""
    self.__checker_lines__ = text.split('\n')
    self.__checker_text__ = text
    self.__checker_tree__ = tree
    self.__checker_on__ = isOn
    self.__checker_option__ = getOption
    self.__checker_found__ = []
    self.__checker_parents__ = {}
    self.__checker_nodes__ = list(ast.walk(tree))
    self.__own_nodes__ = {}
    for node in self.__checker_nodes__:
      for child in ast.iter_child_nodes(node):
        self.__checker_parents__[id(child)] = node

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getNodes(self) -> List[ast.AST]:
    """Gives every node of the tree, walked once."""
    return self.__checker_nodes__

  def _getFound(self) -> List[Finding]:
    """Gives what is found."""
    return list(self.__checker_found__)

  def _column(self, line: int, offset: int) -> int:
    """Gives the column in characters of a column in bytes of 'ast'."""
    lines = self.__checker_lines__
    text = lines[line - 1] if 0 < line <= len(lines) else ''
    return TextUnits.fromBytes(text, offset)

  def _add(self, line: int, column: int, length: int, key: str,
           message: str) -> None:
    """Notes a finding, the column in characters."""
    self.__checker_found__.append((line, column, max(1, length), key,
                                   message))

  def _addNode(self, node: ast.AST, key: str, message: str) -> None:
    """Notes a finding over a node, or its first line."""
    column = self._column(node.lineno, node.col_offset)
    if node.end_lineno == node.lineno:
      length = self._column(node.lineno, node.end_col_offset) - column
    else:
      length = len(self.__checker_lines__[node.lineno - 1]) - column
    self._add(node.lineno, column, length, key, message)

  def _addName(self, node: ast.AST, key: str, message: str) -> None:
    """Notes a finding over the name of a def or class."""
    line = node.lineno
    text = self.__checker_lines__[line - 1]
    found = re.search(r'\b(?:def|class)\s+(%s)\b' % re.escape(node.name),
                      text)
    column = found.start(1) if found else self._column(
        line, node.col_offset)
    self._add(line, column, len(node.name), key, message)

  def _on(self, key: str) -> bool:
    """Tells whether an inspection is made."""
    return self.__checker_on__(key)

  def _option(self, key: str, name: str) -> Any:
    """Gives an option of an inspection."""
    return self.__checker_option__(key, name)

  def _parent(self, node: ast.AST) -> Optional[ast.AST]:
    """Gives the node a node stands in."""
    return self.__checker_parents__.get(id(node))

  def _enclosing(self, node: ast.AST, kinds: tuple) -> Optional[ast.AST]:
    """Gives the innermost node of a kind a node stands in."""
    parent = self._parent(node)
    while parent is not None and not isinstance(parent, kinds):
      parent = self._parent(parent)
    return parent

  def _ownNodes(self, scope: ast.AST) -> List[ast.AST]:
    """Gives the nodes of a scope's own: not those inside an inner
    function, lambda, class or comprehension, but the inner ones
    themselves, and what is worked out in this scope for them: their
    decorators, defaults, bases and first iterable. Worked out once for
    each scope."""
    if id(scope) in self.__own_nodes__:
      return self.__own_nodes__[id(scope)]
    if isinstance(scope, ast.Module):
      pending = list(scope.body)
    elif isinstance(scope, self.FUNCTIONS):
      pending = list(scope.body)
    elif isinstance(scope, ast.Lambda):
      pending = [scope.body]
    elif isinstance(scope, ast.ClassDef):
      pending = list(scope.body)
    else:
      first, *rest = scope.generators
      pending = [first.target, *first.ifs]
      for generator in rest:
        pending += [generator.target, generator.iter, *generator.ifs]
      pending += [scope.key, scope.value] if isinstance(
          scope, ast.DictComp) else [scope.elt]
    own = []
    while pending:
      node = pending.pop()
      own.append(node)
      if isinstance(node, self.FUNCTIONS):
        args = node.args
        pending += [*node.decorator_list, *args.defaults,
                    *[d for d in args.kw_defaults if d is not None]]
        pending += [arg.annotation for arg in self._getParameters(args)
                    if arg.annotation is not None]
        if node.returns is not None:
          pending.append(node.returns)
      elif isinstance(node, ast.Lambda):
        pending += [*node.args.defaults, *[
            d for d in node.args.kw_defaults if d is not None]]
      elif isinstance(node, ast.ClassDef):
        pending += [*node.decorator_list, *node.bases,
                    *[keyword.value for keyword in node.keywords]]
      elif isinstance(node, self.COMPREHENSIONS):
        pending.append(node.generators[0].iter)
      else:
        pending += list(ast.iter_child_nodes(node))
    self.__own_nodes__[id(scope)] = own
    return own

  def _findBound(self, scope: ast.AST) -> Set[str]:
    """Gives the names a scope binds: what it gives a value to, deletes,
    imports, defines, catches as, declares global or nonlocal, and its
    parameters; a name given a value by ':=' in a comprehension is
    bound in the scope around it."""
    names = set()
    if isinstance(scope, (*self.FUNCTIONS, ast.Lambda)):
      names |= {arg.arg for arg in self._getParameters(scope.args)}
    if isinstance(scope, self.COMPREHENSIONS):
      for generator in scope.generators:
        names |= {node.id for node in ast.walk(generator.target)
                  if isinstance(node, ast.Name)}
    for node in self._ownNodes(scope):
      if isinstance(node, ast.Name) and isinstance(
          node.ctx, (ast.Store, ast.Del)):
        names.add(node.id)
      elif isinstance(node, (ast.Import, ast.ImportFrom)):
        for alias in node.names:
          names.add(alias.asname or alias.name.split('.')[0])
      elif isinstance(node, (*self.FUNCTIONS, ast.ClassDef)):
        names.add(node.name)
      elif isinstance(node, ast.ExceptHandler) and node.name:
        names.add(node.name)
      elif isinstance(node, (ast.Global, ast.Nonlocal)):
        names |= set(node.names)
      elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
        names.add(node.name)
      elif isinstance(node, ast.MatchMapping) and node.rest:
        names.add(node.rest)
      if isinstance(node, self.COMPREHENSIONS) and not isinstance(
          scope, self.COMPREHENSIONS):
        names |= {inner.target.id for inner in ast.walk(node)
                  if isinstance(inner, ast.NamedExpr)}
    return names

  def _getBound(self, scope: ast.AST) -> Set[str]:
    """Gives the names a scope binds, worked out once."""
    if self.__scope_names__ is None:
      self.__scope_names__ = {}
      tree = self.__checker_tree__
      module = self._findBound(tree)
      for node in self._getNodes():
        if isinstance(node, ast.Global):
          module |= set(node.names)
      self.__scope_names__[id(tree)] = module
    if id(scope) not in self.__scope_names__:
      self.__scope_names__[id(scope)] = self._findBound(scope)
    return self.__scope_names__[id(scope)]

  def _findChain(self, node: ast.AST) -> List[ast.AST]:
    """Gives the scopes a name read at a node is looked up in, the
    innermost first: its own, the functions around it, the module. A
    class is looked in only from its own body; what a scope works out
    for an inner one, as a default, belongs to the outer."""
    chain, child, parent = [], node, self._parent(node)
    while parent is not None:
      if isinstance(parent, self.SCOPES + (ast.Module,)):
        inside = self._isInsideScope(parent, child)
        if inside and (not chain or not isinstance(parent, ast.ClassDef)):
          chain.append(parent)
      child, parent = parent, self._parent(parent)
    return chain

  def _isInsideScope(self, scope: ast.AST, child: ast.AST) -> bool:
    """Tells whether a direct child of a scope's node lies in the
    scope's own body, not in what is worked out around it; of a
    comprehension, the first iterable is left to 'isResolved'."""
    if isinstance(scope, ast.Module):
      return True
    if isinstance(scope, (*self.FUNCTIONS, ast.ClassDef)):
      if self.__body_ids__ is None:
        self.__body_ids__ = {}
      if id(scope) not in self.__body_ids__:
        self.__body_ids__[id(scope)] = {id(one) for one in scope.body}
      return id(child) in self.__body_ids__[id(scope)]
    if isinstance(scope, ast.Lambda):
      return child is scope.body
    return True

  def _isResolved(self, name: str, node: ast.AST) -> bool:
    """Tells whether a name read at a node is bound in a scope it is
    looked up in, or is a built-in."""
    if name in self.BUILTIN_NAMES or name in self.MODULE_NAMES:
      return True
    chain = self._findChain(node)
    parent = self._parent(node)
    while parent is not None and not isinstance(
        parent, self.SCOPES + (ast.Module,)):
      parent = self._parent(parent)
    if isinstance(parent, self.COMPREHENSIONS):
      generator = parent.generators[0]
      if any(inner is node for inner in ast.walk(generator.iter)):
        #  The first iterable is worked out where the comprehension
        #  stands, a class body too.
        chain = self._findChain(parent)
    return any(name in self._getBound(scope) for scope in chain)

  def _checkUnresolved(self) -> None:
    """unresolvedReference: a name read that no scope binds."""
    key = 'unresolvedReference'
    if not self._on(key) or any(
        isinstance(node, ast.ImportFrom) and any(
            alias.name == '*' for alias in node.names)
        for node in self._getNodes()):
      return
    ignored = {name.strip() for name in self._option(
        key, 'ignored').split(',') if name.strip()}
    for node in self._getNodes():
      if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and (
          node.id not in ignored) and not self._isResolved(node.id, node):
        self._addNode(node, key, "Unresolved reference '%s'" % node.id)

  def _checkParameters(self) -> None:
    """unusedParameter: a parameter its function never reads."""
    key = 'unusedParameter'
    if not self._on(key):
      return
    ignored = re.compile(self._option(key, 'ignoredPattern'))
    inMethods = self._option(key, 'inMethods')
    for node in self._getNodes():
      if not isinstance(node, self.FUNCTIONS) or self._isTrivial(
          node.body) or self._getDecoratorNames(node) & {
          'overload', 'abstractmethod', 'override'}:
        continue
      method = self._isMethod(node, self.__checker_parents__)
      if method and not inMethods:
        continue
      read = set()
      for statement in node.body:
        read |= self._findLoads(statement)
      parameters = self._getParameters(node.args)
      if method and 'staticmethod' not in self._getDecoratorNames(node):
        parameters = parameters[1:]
      for arg in parameters:
        if arg.arg not in read and not ignored.search(arg.arg):
          self._addNode(arg, key, "Parameter '%s' value is not used"
                        % arg.arg)

  def _checkRedeclared(self) -> None:
    """redeclared: a function or class defined again before the first
    is used."""
    key = 'redeclared'
    if not self._on(key):
      return
    for holder in self._getNodes():
      for field in self.BODIES:
        body = getattr(holder, field, None)
        if not isinstance(body, list):
          continue
        defined = {}
        for index, statement in enumerate(body):
          if not isinstance(statement, (*self.FUNCTIONS, ast.ClassDef)):
            continue
          name = statement.name
          if name in defined and not statement.decorator_list and not (
              body[defined[name]].decorator_list):
            between = body[defined[name] + 1:index]
            used = any(name in self._findLoads(one) for one in between)
            if not used:
              self._addName(statement, key, "Redeclared '%s' defined "
                            'above without usage' % name)
          defined[name] = index

  def _checkStatements(self) -> None:
    """statementEffect: an expression standing as a statement that does
    nothing."""
    key = 'statementEffect'
    if not self._on(key):
      return
    kinds = (ast.Name, ast.Attribute, ast.Compare, ast.BinOp,
             ast.UnaryOp, ast.BoolOp, ast.Subscript, ast.List, ast.Tuple,
             ast.Set, ast.Dict, ast.Lambda, ast.Constant)
    for node in self._getNodes():
      if not isinstance(node, ast.Expr) or not isinstance(
          node.value, kinds) or self._hasCall(node.value):
        continue
      if isinstance(node.value, ast.Constant) and (
          isinstance(node.value.value, str)
          or node.value.value is Ellipsis):
        continue
      self._addNode(node, key, 'Statement seems to have no effect')

  def _checkBroad(self) -> None:
    """broadException: 'except Exception' that does not raise again."""
    key = 'broadException'
    if not self._on(key):
      return
    for node in self._getNodes():
      if isinstance(node, ast.ExceptHandler) and isinstance(
          node.type, ast.Name) and node.type.id in (
          'Exception', 'BaseException') and not any(
          isinstance(inner, ast.Raise) for statement in node.body
          for inner in ast.walk(statement)):
        self._addNode(node.type, key, 'Too broad exception clause')

  def _checkStatic(self) -> None:
    """methodMayBeStatic: a method that never uses its instance."""
    key = 'methodMayBeStatic'
    if not self._on(key):
      return
    inSubclasses = self._option(key, 'inSubclasses')
    for owner in self._getNodes():
      if not isinstance(owner, ast.ClassDef):
        continue
      based = [base for base in owner.bases if not (
          isinstance(base, ast.Name) and base.id == 'object')]
      if based and not inSubclasses:
        continue
      for node in owner.body:
        if not isinstance(node, self.FUNCTIONS) or node.decorator_list or (
            node.name.startswith('__') and node.name.endswith('__')) or (
            self._isTrivial(node.body)):
          continue
        arguments = node.args.posonlyargs + node.args.args
        if not arguments:
          continue
        first = arguments[0].arg
        read = set()
        for statement in node.body:
          read |= self._findLoads(statement)
        if first not in read and 'super' not in read:
          self._addName(node, key, "Method '%s' may be 'static'"
                        % node.name)

  @classmethod
  def _walkOwn(cls, function: ast.AST) -> List[ast.AST]:
    """Gives the nodes of a function, not those of the functions,
    classes and lambdas inside it, whose 'self' is another."""
    found, waiting = [], list(ast.iter_child_nodes(function))
    while waiting:
      node = waiting.pop()
      found.append(node)
      if not isinstance(node, (*cls.FUNCTIONS, ast.ClassDef, ast.Lambda)):
        waiting += list(ast.iter_child_nodes(node))
    return found

  def _checkOutsideInit(self) -> None:
    """attributeOutsideInit: an attribute of an instance given its first
    value outside '__init__' and the class body."""
    key = 'attributeOutsideInit'
    if not self._on(key):
      return
    for owner in self._getNodes():
      if not isinstance(owner, ast.ClassDef):
        continue
      declared = set()
      for statement in owner.body:
        if isinstance(statement, (ast.Assign, ast.AnnAssign,
                                  ast.AugAssign)):
          targets = statement.targets if isinstance(
              statement, ast.Assign) else [statement.target]
          for target in targets:
            declared |= {node.id for node in ast.walk(target)
                         if isinstance(node, ast.Name)}
        elif isinstance(statement, (*self.FUNCTIONS, ast.ClassDef)):
          declared.add(statement.name)
      methods = [node for node in owner.body
                 if isinstance(node, self.FUNCTIONS)
                 and node.args.posonlyargs + node.args.args]
      for method in methods:
        if method.name in ('__init__', '__new__', 'setUp', '__post_init__'):
          declared |= self._findSelfStores(method)
      for method in methods:
        if method.name in ('__init__', '__new__', 'setUp',
                           '__post_init__', 'setUpClass') or (
            self._getDecoratorNames(method) & {'staticmethod',
                                                'classmethod'}):
          continue
        first = (method.args.posonlyargs + method.args.args)[0].arg
        for node in self._walkOwn(method):
          if isinstance(node, ast.Attribute) and isinstance(
              node.ctx, ast.Store) and isinstance(node.value, ast.Name) and (
              node.value.id == first) and node.attr not in declared:
            declared.add(node.attr)
            self._addNode(node, key, "Instance attribute '%s' defined "
                          'outside __init__' % node.attr)

  @staticmethod
  def _findSelfStores(method: ast.AST) -> Set[str]:
    """Gives the attributes of its instance a method gives values to."""
    first = (method.args.posonlyargs + method.args.args)[0].arg
    return {node.attr for node in ast.walk(method)
            if isinstance(node, ast.Attribute) and isinstance(
                node.ctx, ast.Store) and isinstance(node.value, ast.Name)
            and node.value.id == first}

  def _checkProtected(self) -> None:
    """protectedMember: a member named with one '_' reached from outside
    its class."""
    key = 'protectedMember'
    if not self._on(key):
      return
    pattern = re.compile(r'^_[^_]')
    for node in self._getNodes():
      if isinstance(node, ast.ImportFrom):
        for alias in node.names:
          if pattern.match(alias.name):
            self._addNode(node, key, "Access to a protected member '%s' "
                          'of a module' % alias.name)
        continue
      if not isinstance(node, ast.Attribute) or not pattern.match(
          node.attr):
        continue
      value = node.value
      if isinstance(value, ast.Call) and isinstance(
          value.func, ast.Name) and value.func.id == 'super':
        continue
      owner = self._enclosing(node, (ast.ClassDef,))
      if owner is not None and node.attr in self._findMembers(owner):
        continue
      method = self._enclosing(node, self.FUNCTIONS)
      if isinstance(value, ast.Name) and method is not None and (
          method.args.posonlyargs + method.args.args) and value.id == (
          (method.args.posonlyargs + method.args.args)[0].arg) and (
          owner is not None):
        continue
      self._addNode(node, key, "Access to a protected member '%s' of a "
                    'class' % node.attr)

  def _findMembers(self, owner: ast.ClassDef) -> Set[str]:
    """Gives the names a class body and its methods give its members,
    worked out once for each class."""
    if self.__class_members__ is None:
      self.__class_members__ = {}
    if id(owner) in self.__class_members__:
      return self.__class_members__[id(owner)]
    names = set()
    for statement in owner.body:
      if isinstance(statement, (*self.FUNCTIONS, ast.ClassDef)):
        names.add(statement.name)
        if isinstance(statement, self.FUNCTIONS) and (
            statement.args.posonlyargs + statement.args.args):
          names |= self._findSelfStores(statement)
      elif isinstance(statement, (ast.Assign, ast.AnnAssign)):
        targets = statement.targets if isinstance(
            statement, ast.Assign) else [statement.target]
        for target in targets:
          names |= {node.id for node in ast.walk(target)
                    if isinstance(node, ast.Name)}
    self.__class_members__[id(owner)] = names
    return names

  def _checkSuperInit(self) -> None:
    """missingSuperInit: '__init__' of a class with a base that never
    calls the base's."""
    key = 'missingSuperInit'
    if not self._on(key):
      return
    for owner in self._getNodes():
      if not isinstance(owner, ast.ClassDef) or not [
          base for base in owner.bases if not (
              isinstance(base, ast.Name) and base.id in (
                  'object', 'Generic', 'Protocol'))]:
        continue
      for node in owner.body:
        if isinstance(node, self.FUNCTIONS) and node.name == '__init__' and (
            not any(isinstance(inner, ast.Attribute) and inner.attr == (
                '__init__') for inner in ast.walk(node))):
          self._addName(node, key, 'Call to __init__ of super class is '
                        'missed')

  def _findClasses(self) -> Dict[str, ast.ClassDef]:
    """Gives the classes at the top of the module, by name."""
    return {node.name: node for node in self.__checker_tree__.body
            if isinstance(node, ast.ClassDef)}

  @staticmethod
  def _describe(node: ast.AST) -> Tuple[int, int, Set[str], bool, bool]:
    """Gives of a function: how many positional parameters it takes past
    the first, how many of them it needs, its keyword-only ones that
    have no default, and whether it takes '*args' and '**kwargs'."""
    arguments = node.args
    positional = (arguments.posonlyargs + arguments.args)[1:]
    needed = len(positional) - len(arguments.defaults)
    keywords = {arg.arg for arg, default in zip(
        arguments.kwonlyargs, arguments.kw_defaults) if default is None}
    return (len(positional), max(0, needed), keywords,
            arguments.vararg is not None, arguments.kwarg is not None)

  def _checkOverriding(self) -> None:
    """signatureMismatch: a method whose parameters do not fit those of
    the method it overrides in a base class of the same file."""
    key = 'signatureMismatch'
    if not self._on(key):
      return
    classes = self._findClasses()
    for owner in classes.values():
      for base in owner.bases:
        if not isinstance(base, ast.Name) or base.id not in classes:
          continue
        inherited = {node.name: node for node in classes[base.id].body
                     if isinstance(node, self.FUNCTIONS)
                     and not node.decorator_list}
        for node in owner.body:
          if not isinstance(node, self.FUNCTIONS) or node.decorator_list or (
              node.name not in inherited) or node.name.startswith('__'):
            continue
          taken, needed, keywords, star, starStar = self._describe(node)
          baseTaken, baseNeeded, baseKeywords, _, _ = self._describe(
              inherited[node.name])
          if (taken < baseTaken and not star) or needed > baseNeeded or (
              keywords - baseKeywords and not starStar):
            self._addName(node, key, "Signature of method '%s' does not "
                          "match that of the base method in class '%s'"
                          % (node.name, base.id))

  def _checkCalls(self) -> None:
    """wrongCallArguments: a call of a function of the same module that
    its parameters do not take."""
    key = 'wrongCallArguments'
    if not self._on(key):
      return
    tree = self.__checker_tree__
    functions = {}
    counts = {}
    for node in tree.body:
      if isinstance(node, (*self.FUNCTIONS, ast.ClassDef)):
        counts[node.name] = counts.get(node.name, 0) + 1
        if isinstance(node, self.FUNCTIONS) and not node.decorator_list:
          functions[node.name] = node
    stored = {node.id for node in self._getNodes() if isinstance(
        node, ast.Name) and isinstance(node.ctx, ast.Store)}
    for node in self._getNodes():
      if not isinstance(node, ast.Call) or not isinstance(
          node.func, ast.Name) or node.func.id not in functions or (
          counts[node.func.id] > 1) or node.func.id in stored:
        continue
      if any(isinstance(arg, ast.Starred) for arg in node.args) or any(
          keyword.arg is None for keyword in node.keywords):
        continue
      chain = self._findChain(node.func)
      if any(node.func.id in self._getBound(scope)
             for scope in chain[:-1]):
        continue
      said = self._matchCall(functions[node.func.id], node)
      if said:
        self._addNode(node, key, said)

  @staticmethod
  def _matchCall(function: ast.AST, call: ast.Call) -> Optional[str]:
    """Tells what in a call a function's parameters do not take, or
    None."""
    arguments = function.args
    positional = arguments.posonlyargs + arguments.args
    names = [arg.arg for arg in positional]
    if len(call.args) > len(positional) and arguments.vararg is None:
      return 'Too many positional arguments for %s()' % function.name
    given = set(names[:len(call.args)])
    keywordOnly = [arg.arg for arg in arguments.kwonlyargs]
    for keyword in call.keywords:
      if keyword.arg in given:
        return "Parameter '%s' is given twice" % keyword.arg
      if keyword.arg in [arg.arg for arg in arguments.posonlyargs]:
        return "Parameter '%s' is positional only" % keyword.arg
      if keyword.arg not in names and keyword.arg not in keywordOnly and (
          arguments.kwarg is None):
        return "Unexpected argument '%s'" % keyword.arg
      given.add(keyword.arg)
    defaulted = names[len(names) - len(arguments.defaults):] if (
        arguments.defaults) else []
    for name in names:
      if name not in given and name not in defaulted:
        return "Parameter '%s' unfilled" % name
    for arg, default in zip(arguments.kwonlyargs, arguments.kw_defaults):
      if default is None and arg.arg not in given:
        return "Parameter '%s' unfilled" % arg.arg
    return None

  def _checkUnbound(self) -> None:
    """unboundLocal: a local variable read before any value is given to
    it in its function."""
    key = 'unboundLocal'
    if not self._on(key):
      return
    for function in self._getNodes():
      if not isinstance(function, self.FUNCTIONS):
        continue
      declared, parameters = set(), {
          arg.arg for arg in self._getParameters(function.args)}
      stores, loads = {}, []
      for node in self._ownNodes(function):
        if isinstance(node, (ast.Global, ast.Nonlocal)):
          declared |= set(node.names)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
          loads.append(node)
        else:
          for name, place in self._findBinding(node):
            stores.setdefault(name, []).append(place)
      for node in sorted(loads, key=lambda n: (n.lineno, n.col_offset)):
        name = node.id
        if name in declared or name in parameters or name not in stores:
          continue
        place = (node.lineno, node.col_offset)
        if place < min(stores[name]) and not self._isInLoopWith(
            node, name, function):
          stores.pop(name)
          self._addNode(node, key, "Local variable '%s' might be "
                        'referenced before assignment' % name)

  def _findBinding(self, node: ast.AST) -> List[Tuple[str, tuple]]:
    """Gives the names a node binds and where the binding takes hold:
    after the value of an assignment, the iterable of a 'for', the
    context of a 'with'; at the node for the others."""
    found = []
    if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)) and (
        node.value is not None):
      targets = node.targets if isinstance(node, ast.Assign) else [
          node.target]
      after = (node.value.end_lineno, node.value.end_col_offset)
      if isinstance(node, ast.AugAssign):
        after = (node.lineno, node.col_offset)
      for target in targets:
        found += [(name.id, after) for name in ast.walk(target)
                  if isinstance(name, ast.Name) and isinstance(
                      name.ctx, ast.Store)]
    elif isinstance(node, (ast.For, ast.AsyncFor)):
      after = (node.iter.end_lineno, node.iter.end_col_offset)
      found += [(name.id, after) for name in ast.walk(node.target)
                if isinstance(name, ast.Name) and isinstance(
                    name.ctx, ast.Store)]
    elif isinstance(node, (ast.With, ast.AsyncWith)):
      for item in node.items:
        if item.optional_vars is not None:
          after = (item.context_expr.end_lineno,
                   item.context_expr.end_col_offset)
          found += [(name.id, after) for name in ast.walk(
              item.optional_vars) if isinstance(name, ast.Name)
                    and isinstance(name.ctx, ast.Store)]
    elif isinstance(node, ast.NamedExpr):
      found.append((node.target.id, (node.value.end_lineno,
                                     node.value.end_col_offset)))
    elif isinstance(node, (ast.Import, ast.ImportFrom)):
      found += [(alias.asname or alias.name.split('.')[0],
                 (node.lineno, node.col_offset)) for alias in node.names]
    elif isinstance(node, (*self.FUNCTIONS, ast.ClassDef)):
      found.append((node.name, (node.lineno, node.col_offset)))
    elif isinstance(node, ast.ExceptHandler) and node.name:
      found.append((node.name, (node.lineno, node.col_offset)))
    elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Del):
      found.append((node.id, (node.lineno, node.col_offset)))
    elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
      found.append((node.name, (node.lineno, node.col_offset)))
    return found

  def _isInLoopWith(self, node: ast.AST, name: str,
                    function: ast.AST) -> bool:
    """Tells whether a read stands in a loop of its function that gives
    the name a value, from a round before."""
    parent = self._parent(node)
    while parent is not None and parent is not function:
      if isinstance(parent, (ast.For, ast.AsyncFor, ast.While)) and any(
          found == name for inner in ast.walk(parent)
          for found, _ in self._findBinding(inner)):
        return True
      parent = self._parent(parent)
    return False

  def _checkAwait(self) -> None:
    """notAwaited: a coroutine of the same file called as a statement,
    not awaited."""
    key = 'notAwaited'
    if not self._on(key):
      return
    tree = self.__checker_tree__
    plain = {node.name for node in tree.body
             if isinstance(node, ast.AsyncFunctionDef)}
    for node in self._getNodes():
      if not isinstance(node, ast.Expr) or not isinstance(
          node.value, ast.Call):
        continue
      called = node.value.func
      name = None
      if isinstance(called, ast.Name) and called.id in plain:
        name = called.id
      elif isinstance(called, ast.Attribute) and isinstance(
          called.value, ast.Name) and called.value.id in ('self', 'cls'):
        owner = self._enclosing(node, (ast.ClassDef,))
        if owner is not None and any(
            isinstance(one, ast.AsyncFunctionDef) and one.name == (
                called.attr) for one in owner.body):
          name = called.attr
      if name is not None:
        self._addNode(node, key, "Coroutine '%s' is not awaited" % name)

  def _checkDocstrings(self) -> None:
    """missingDocstring: a module, class or function without a docstring,
    or with an empty one."""
    key = 'missingDocstring'
    if not self._on(key):
      return
    private = self._option(key, 'private')
    dunder = self._option(key, 'dunder')
    tree = self.__checker_tree__
    if tree.body:
      docstring = self._getDocstring(tree)
      if docstring is None or not docstring.value.strip():
        self._add(1, 0, 1, key, 'Missing docstring of the module')
    for node in self._getNodes():
      if not isinstance(node, (*self.FUNCTIONS, ast.ClassDef)):
        continue
      name = node.name
      if name.startswith('__') and name.endswith('__'):
        if not dunder:
          continue
      elif name.startswith('_') and not private:
        continue
      if self._getDecoratorNames(node) & {'overload', 'setter',
                                           'deleter'}:
        continue
      docstring = self._getDocstring(node)
      if docstring is None or not docstring.value.strip():
        self._addName(node, key, "Missing docstring of '%s'" % name)

  def _checkNaming(self) -> None:
    """N801, N802, N803 and N806: the names of classes, functions,
    arguments and variables of functions, as PEP 8 writes them."""
    words = re.compile(r'^_*[A-Z][A-Za-z0-9]*$')
    lower = re.compile(r'^_*[a-z0-9_]*$')
    ignored = {name.strip() for name in self._option(
        'N802', 'ignored').split(',') if name.strip()}
    for node in self._getNodes():
      if isinstance(node, ast.ClassDef) and self._on('N801') and not (
          words.match(node.name)):
        self._addName(node, 'N801', "Class name '%s' should use CapWords"
                      % node.name)
      if not isinstance(node, self.FUNCTIONS):
        continue
      dunder = node.name.startswith('__') and node.name.endswith('__')
      if self._on('N802') and not dunder and node.name not in ignored and (
          not lower.match(node.name)):
        self._addName(node, 'N802', "Function name '%s' should be "
                      'lowercase' % node.name)
      if self._on('N803'):
        for arg in self._getParameters(node.args):
          if not lower.match(arg.arg):
            self._addNode(arg, 'N803', "Argument name '%s' should be "
                          'lowercase' % arg.arg)
      if self._on('N806'):
        seen = set()
        for inner in self._ownNodes(node):
          if isinstance(inner, ast.Name) and isinstance(
              inner.ctx, ast.Store) and inner.id not in seen and not (
              lower.match(inner.id)):
            seen.add(inner.id)
            self._addNode(inner, 'N806', "Variable '%s' in function "
                          'should be lowercase' % inner.id)

  def _checkParentheses(self) -> None:
    """redundantParentheses: the test of an 'if', 'elif' or 'while', or
    the value of a 'return', in parentheses it does not need."""
    key = 'redundantParentheses'
    if not self._on(key):
      return
    lines = self.__checker_lines__
    for node in self._getNodes():
      if isinstance(node, (ast.If, ast.While)):
        inner, closing = node.test, ':'
      elif isinstance(node, ast.Return) and node.value is not None and (
          not isinstance(node.value, ast.NamedExpr)):
        inner, closing = node.value, ''
      else:
        continue
      if isinstance(inner, (ast.Yield, ast.YieldFrom)):
        continue
      if inner.lineno != inner.end_lineno or inner.lineno != node.lineno:
        continue
      held = lines[inner.lineno - 1]
      first = self._column(inner.lineno, inner.col_offset)
      last = self._column(inner.lineno, inner.end_col_offset)
      before, after = held[:first].rstrip(), held[last:].lstrip()
      if not before.endswith('(') or not after.startswith(')'):
        continue
      rest = after[1:].lstrip()
      if closing and not rest.startswith(closing):
        continue
      if not closing and rest and not rest.startswith('#'):
        continue
      opening = len(before) - 1
      self._add(inner.lineno, opening, held.index(')', last) - opening + 1,
                key, 'Remove redundant parentheses')

  def _checkAugmented(self) -> None:
    """augmentedAssignment: 'x = x + y', as 'x += y'."""
    key = 'augmentedAssignment'
    if not self._on(key):
      return
    for node in self._getNodes():
      if isinstance(node, ast.Assign) and len(node.targets) == 1 and (
          isinstance(node.targets[0], ast.Name)) and isinstance(
          node.value, ast.BinOp) and isinstance(
          node.value.left, ast.Name) and node.value.left.id == (
          node.targets[0].id):
        self._addNode(node, key, 'Assignment can be replaced with an '
                      'augmented assignment')

  def _checkCreation(self) -> None:
    """dictLiteral and listLiteral: an empty dict filled by the statements
    after it, or an empty list appended to, which a literal writes at
    once."""
    for holder in self._getNodes():
      for field in self.BODIES:
        body = getattr(holder, field, None)
        if not isinstance(body, list):
          continue
        for statement, after in zip(body, body[1:]):
          if not isinstance(statement, ast.Assign) or len(
              statement.targets) != 1 or not isinstance(
              statement.targets[0], ast.Name):
            continue
          name = statement.targets[0].id
          value = statement.value
          if isinstance(value, ast.Dict) and not value.keys and (
              self._on('dictLiteral')) and isinstance(
              after, ast.Assign) and len(after.targets) == 1 and isinstance(
              after.targets[0], ast.Subscript) and isinstance(
              after.targets[0].value, ast.Name) and (
              after.targets[0].value.id == name):
            self._addNode(statement, 'dictLiteral', 'This dictionary '
                          'creation could be rewritten as a dictionary '
                          'literal')
          if isinstance(value, ast.List) and not value.elts and (
              self._on('listLiteral')) and isinstance(
              after, ast.Expr) and isinstance(after.value, ast.Call) and (
              isinstance(after.value.func, ast.Attribute)) and (
              after.value.func.attr == 'append') and isinstance(
              after.value.func.value, ast.Name) and (
              after.value.func.value.id == name):
            self._addNode(statement, 'listLiteral', 'This list creation '
                          'could be rewritten as a list literal')

  def _checkChains(self) -> None:
    """comparisonChain: 'a < b and b < c', as 'a < b < c'."""
    key = 'comparisonChain'
    if not self._on(key):
      return
    for node in self._getNodes():
      if not isinstance(node, ast.BoolOp) or not isinstance(
          node.op, ast.And):
        continue
      for left, right in zip(node.values, node.values[1:]):
        if isinstance(left, ast.Compare) and isinstance(
            right, ast.Compare) and ast.dump(left.comparators[-1]) == (
            ast.dump(right.left)) and not self._hasCall(right.left):
          self._addNode(node, key, 'Simplify chained comparison')
          break

  def _checkBackslashes(self) -> None:
    """unnecessaryBackslash: a backslash that goes on to the next line
    inside brackets, which go on by themselves."""
    key = 'unnecessaryBackslash'
    if not self._on(key):
      return
    lines = self.__checker_lines__
    depth, ends, strings = 0, {}, set()
    for token in tokenize.generate_tokens(
        io.StringIO(self.__checker_text__).readline):
      if token.type == tokenize.OP and token.string in '([{':
        depth += 1
      elif token.type == tokenize.OP and token.string in ')]}':
        depth -= 1
      if token.type == tokenize.STRING and token.start[0] != token.end[0]:
        strings |= set(range(token.start[0], token.end[0]))
      ends[token.end[0]] = depth
    for number, depth in ends.items():
      held = lines[number - 1] if number <= len(lines) else ''
      if depth > 0 and held.rstrip().endswith('\\') and (
          number not in strings):
        column = len(held.rstrip()) - 1
        self._add(number, column, 1, key, 'Unnecessary backslash in an '
                  'expression')

  def _checkHints(self) -> None:
    """missingTypeHint: a parameter of a function, not its instance or
    class, without a type hint, and with the option a function without
    a type hint of its return."""
    key = 'missingTypeHint'
    if not self._on(key):
      return
    returns = self._option(key, 'returns')
    for node in self._getNodes():
      if not isinstance(node, self.FUNCTIONS):
        continue
      parameters = self._getParameters(node.args)
      if self._isMethod(node, self.__checker_parents__) and (
          'staticmethod' not in self._getDecoratorNames(node)) and (
          parameters) and parameters[0] in (
          node.args.posonlyargs + node.args.args):
        parameters = parameters[1:]
      for arg in parameters:
        if arg.annotation is None:
          self._addNode(arg, key, "Parameter '%s' has no type hint"
                        % arg.arg)
      if returns and node.returns is None:
        self._addName(node, key, "Function '%s' has no type hint of its "
                      'return' % node.name)

  def _checkQuotes(self) -> None:
    """singleQuotedDocstring: a docstring not in triple double quotes."""
    key = 'singleQuotedDocstring'
    if not self._on(key):
      return
    for node in self._getNodes():
      if not isinstance(node, (ast.Module, *self.FUNCTIONS, ast.ClassDef)):
        continue
      docstring = self._getDocstring(node)
      if docstring is None:
        continue
      held = self.__checker_lines__[docstring.lineno - 1]
      start = self._column(docstring.lineno, docstring.col_offset)
      written = held[start:].lstrip('rRuU')
      if not written.startswith('"""'):
        self._addNode(docstring, key, 'Triple double-quoted strings should '
                      'be used for docstrings')

  def _checkShadowing(self) -> None:
    """shadowingNames: a parameter or local variable of a function named
    as a name of the module."""
    key = 'shadowingNames'
    if not self._on(key):
      return
    ignored = re.compile(self._option(key, 'ignoredPattern'))
    module = self._getBound(self.__checker_tree__)
    for function in self._getNodes():
      if not isinstance(function, self.FUNCTIONS):
        continue
      declared = set()
      for node in self._ownNodes(function):
        if isinstance(node, (ast.Global, ast.Nonlocal)):
          declared |= set(node.names)
      seen = set()
      places = [(arg.arg, arg) for arg in self._getParameters(
          function.args)]
      places += [(node.id, node) for node in self._ownNodes(function)
                 if isinstance(node, ast.Name) and isinstance(
                     node.ctx, ast.Store)]
      for name, node in places:
        if name in module and name not in declared and name not in seen \
            and not ignored.search(name) and name not in ('self', 'cls'):
          seen.add(name)
          self._addNode(node, key, "Shadows name '%s' from outer scope"
                        % name)

  def _checkFirstParameters(self) -> None:
    """methodParameters: a method without a first parameter, or with one
    not named 'self', 'cls' for a class method, as Python writes them."""
    key = 'methodParameters'
    if not self._on(key):
      return
    for owner in self._getNodes():
      if not isinstance(owner, ast.ClassDef):
        continue
      meta = owner.name.endswith('Meta') or any(
          (isinstance(base, ast.Name) and (base.id == 'type' or base.id
                                            .endswith('Meta')))
          or (isinstance(base, ast.Attribute) and base.attr.endswith(
              'Meta')) for base in owner.bases)
      for node in owner.body:
        if not isinstance(node, self.FUNCTIONS):
          continue
        decorators = self._getDecoratorNames(node)
        if 'staticmethod' in decorators:
          continue
        positional = node.args.posonlyargs + node.args.args
        if not positional:
          if node.args.vararg is None:
            self._addName(node, key, 'Method must have a first parameter, '
                          "usually called 'self'")
          continue
        first = positional[0].arg
        classLike = 'classmethod' in decorators or node.name in (
            '__new__', '__init_subclass__', '__class_getitem__')
        allowed = {'cls', 'mcs', 'mcls', 'metacls'} if classLike or meta \
            else {'self'}
        if meta and not classLike:
          allowed.add('self')
        if first not in allowed:
          wanted = 'cls' if classLike else 'self'
          self._addNode(positional[0], key, "Usually the first parameter "
                        "of a method is named '%s'" % wanted)

  def _checkGlobals(self) -> None:
    """globalUndefined: 'global x' of a name the module never gives a
    value."""
    key = 'globalUndefined'
    if not self._on(key):
      return
    tree = self.__checker_tree__
    module = self._findBound(tree)
    for node in self._getNodes():
      if isinstance(node, ast.Global):
        for name in node.names:
          if name not in module:
            self._addNode(node, key, "Global variable '%s' is undefined "
                          'at the module level' % name)

  def _checkBalance(self) -> None:
    """tupleBalance: 'a, b = 1, 2, 3', more or fewer values than
    names."""
    key = 'tupleBalance'
    if not self._on(key):
      return
    kinds = (ast.Tuple, ast.List)
    for node in self._getNodes():
      if not isinstance(node, ast.Assign) or not isinstance(
          node.value, kinds):
        continue
      for target in node.targets:
        if not isinstance(target, kinds) or any(
            isinstance(one, ast.Starred)
            for one in [*target.elts, *node.value.elts]):
          continue
        if len(target.elts) != len(node.value.elts):
          said = 'Too many values to unpack' if len(target.elts) < len(
              node.value.elts) else 'Need more values to unpack'
          self._addNode(node, key, said)

  def _checkFormats(self) -> None:
    """stringFormat: a string formatted by '%' or '.format' with more or
    fewer arguments than it has places."""
    key = 'stringFormat'
    if not self._on(key):
      return
    percent = re.compile(r'%(?:\((?P<name>[^)]*)\))?[-#0 +]*(?:\*|\d+)?'
                         r'(?:\.(?:\*|\d+))?[hlL]?(?P<kind>[diouxXeEfFgG'
                         r'cdrsa%])')
    for node in self._getNodes():
      if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod) and (
          isinstance(node.left, ast.Constant)) and isinstance(
          node.left.value, str) and isinstance(node.right, ast.Tuple) and (
          not any(isinstance(one, ast.Starred)
                  for one in node.right.elts)):
        places = [found for found in percent.finditer(node.left.value)
                  if found.group('kind') != '%']
        if any(found.group('name') is not None for found in places):
          continue
        stars = sum(found.group(0).count('*') for found in places)
        if len(places) + stars != len(node.right.elts):
          self._addNode(node, key, 'The format string has %d places and '
                        'the tuple %d values' % (len(places) + stars, len(
                            node.right.elts)))
      elif isinstance(node, ast.Call) and isinstance(
          node.func, ast.Attribute) and node.func.attr == 'format' and (
          isinstance(node.func.value, ast.Constant)) and isinstance(
          node.func.value.value, str) and not any(
          isinstance(one, ast.Starred) for one in node.args) and not any(
          keyword.arg is None for keyword in node.keywords):
        try:
          fields = [found[1] for found in string.Formatter().parse(
              node.func.value.value) if found[1] is not None]
        except ValueError:
          continue
        if any(field and not field.isdigit() and not field.isidentifier()
               for field in fields):
          continue
        auto = [field for field in fields if field == '']
        numbered = [int(field) for field in fields if field.isdigit()]
        named = {field for field in fields if field.isidentifier()}
        wanted = len(auto) if auto else (max(numbered) + 1 if numbered
                                         else 0)
        given = {keyword.arg for keyword in node.keywords}
        if len(node.args) < wanted or named - given:
          self._addNode(node, key, 'Too few arguments for the format '
                        'string')

  def _checkInitReturn(self) -> None:
    """returnInInit: '__init__' returning a value."""
    key = 'returnInInit'
    if not self._on(key):
      return
    for node in self._getNodes():
      if isinstance(node, self.FUNCTIONS) and node.name == '__init__' and (
          self._isMethod(node, self.__checker_parents__)):
        for inner in ast.walk(node):
          if isinstance(inner, ast.Return) and inner.value is not None and (
              not (isinstance(inner.value, ast.Constant)
                   and inner.value.value is None)) and self._enclosing(
              inner, self.FUNCTIONS) is node:
            self._addNode(inner, key, '__init__ should return None')

  def _checkExceptOrder(self) -> None:
    """exceptOrder: an 'except' that an 'except' of a base class before
    it always catches first."""
    key = 'exceptOrder'
    if not self._on(key):
      return
    known = {name: getattr(builtins, name) for name in self.BUILTIN_NAMES
             if isinstance(getattr(builtins, name), type) and issubclass(
                 getattr(builtins, name), BaseException)}
    for node in self._getNodes():
      if not isinstance(node, ast.Try):
        continue
      seen = []
      for handler in node.handlers:
        caught = handler.type
        names = [caught] if isinstance(caught, ast.Name) else (
            list(caught.elts) if isinstance(caught, ast.Tuple) else [])
        for one in names:
          if not isinstance(one, ast.Name) or one.id not in known:
            continue
          for before in seen:
            if issubclass(known[one.id], known[before]):
              self._addNode(one, key, "'%s', a subclass of '%s', is "
                            'caught by the clause before' % (one.id,
                                                             before))
              break
        seen += [one.id for one in names
                 if isinstance(one, ast.Name) and one.id in known]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def check(cls, text: str, tree: ast.Module, isOn: IsOn,
            getOption: GetOption) -> List[Finding]:
    """Gives what the inspections that are on find in a text Python
    took, as the tree it made."""
    checker = cls(text, tree, isOn, getOption)
    for name in sorted(dir(checker)):
      if name.startswith('_check') and callable(getattr(checker, name)):
        getattr(checker, name)()
    return sorted(checker._getFound())
