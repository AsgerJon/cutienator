"""ImportFinder finds the imports that would give a file of Python a
name it reads and no scope binds, and writes one into the file."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import importlib
import importlib.util
import os
import re
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Iterable, List, Optional, Tuple

  from ._environment_index import EnvironmentIndex

  Symbol = Tuple[str, str, str, int]


class ImportFinder:
  """
  The imports that would bind a name, as Alt+Enter offers them for an
  unresolved reference, PyCharm's 'Import this name':

  - a class or function defined at the top of a file of the folder open,
    by the index of the folder (see 'ProjectIndex'); from a file in the
    same package as the file edited, written relative ('from ._x import
    Y', 'from ..kit import Y'), else from the top of its packages; from
    the nearest package whose '__init__.py' imports the name, where one
    does, rather than from the file it is defined in;
  - a class of a part of cutienator, by the names each part lists in
    its '__all__' ('from cutienator.QtWidgets import QLabel');
  - a public name of one of the modules of Python's library in
    'LIBRARY' ('from typing import Optional');
  - a module of Python's library, or one Python finds installed
    ('import json').
  Given the 'EnvironmentIndex' of the project, once it has scanned, the
  modules installed and their names are those of the project's own
  environment instead of CutiePy's: a name a package offers at its top
  or in a module one step in ('from numpy import array'), and the
  modules there are; see 'findImports'.

  'addImport' writes an import into a text: the name added to an
  'from' import of its module at the top of the file where there is
  one, else the import as a line of its own after the last import at
  the top of the file, or after its docstring and '__future__' import.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPackages(path: str) -> List[str]:
    """Gives the folders of the packages a file of Python is in, the
    innermost first: each folder up from it that has an '__init__.py'."""
    found = []
    folder = os.path.dirname(os.path.abspath(path))
    while os.path.isfile(os.path.join(folder, '__init__.py')):
      found.append(folder)
      parent = os.path.dirname(folder)
      if parent == folder:
        break
      folder = parent
    return found

  @classmethod
  def findModuleName(cls, path: str) -> List[str]:
    """Gives the dotted name of a file of Python as its parts, from the
    top of its packages; a package's '__init__.py' is the package."""
    packages = cls.findPackages(path)
    top = os.path.dirname(packages[-1]) if packages else os.path.dirname(
        os.path.abspath(path))
    relative = os.path.relpath(os.path.abspath(path), top)
    parts = relative[:-3].split(os.sep) if relative.endswith('.py') else (
        relative.split(os.sep))
    if parts[-1] == '__init__':
      parts = parts[:-1]
    return parts

  @staticmethod
  def _readImported(path: str) -> frozenset:
    """Gives the names a file of Python binds by its imports at the top
    of it, or none when it cannot be read."""
    try:
      with open(path, encoding='utf-8') as file:
        tree = ast.parse(file.read())
    except (OSError, SyntaxError, UnicodeDecodeError, ValueError):
      return frozenset()
    names = set()
    for node in tree.body:
      if isinstance(node, (ast.Import, ast.ImportFrom)):
        for alias in node.names:
          names.add(alias.asname or alias.name.split('.')[0])
    return frozenset(names)

  @classmethod
  def _findLibraryNames(cls) -> Dict[str, List[str]]:
    """Gives the modules of 'LIBRARY' each public name is in, read once."""
    if cls.__library_names__ is None:
      found = {}  # type: Dict[str, List[str]]
      for module in cls.LIBRARY:
        try:
          loaded = importlib.import_module(module)
        except ImportError:
          continue
        names = getattr(loaded, '__all__', None) or [
            name for name in dir(loaded) if not name.startswith('_')]
        for name in names:
          found.setdefault(name, []).append(module)
      cls.__library_names__ = found
    return cls.__library_names__

  @classmethod
  def _findCuteNames(cls) -> Dict[str, List[str]]:
    """Gives the parts of cutienator each class is in, by the '__all__'
    of each part, read once from its file, not imported."""
    if cls.__cute_names__ is None:
      found = {}  # type: Dict[str, List[str]]
      try:
        import cutienator
        root = os.path.dirname(cutienator.__file__)
      except ImportError:
        root = None
      for part in sorted(os.listdir(root)) if root else ():
        path = os.path.join(root, part, '__init__.py')
        if not part.startswith('Qt') or not os.path.isfile(path):
          continue
        with open(path, encoding='utf-8') as file:
          text = file.read()
        listed = re.search(r'__all__ = \((.*?)\)', text, re.S)
        if listed is None:
          continue
        for name in re.findall(r"'(\w+)'", listed.group(1)):
          found.setdefault(name, []).append('cutienator.%s' % part)
      cls.__cute_names__ = found
    return cls.__cute_names__

  @staticmethod
  def isModule(name: str) -> bool:
    """Tells whether a name is a module of Python's library, or one
    Python finds installed, at the top of its packages."""
    if name in getattr(sys, 'stdlib_module_names', ()):
      return True
    if name in sys.builtin_module_names:
      return True
    try:
      return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
      return False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The modules of Python's library whose names are offered.
  LIBRARY = ('typing', 'collections', 'collections.abc', 'dataclasses',
             'functools', 'itertools', 'pathlib', 'enum', 'abc', 'datetime',
             'contextlib', 'decimal', 'fractions', 'textwrap', 'string',
             'types', 'copy', 'pprint', 'math', 'random', 'time', 'json',
             'subprocess', 'shutil', 'tempfile', 'threading', 'queue',
             'io', 'operator', 'heapq', 'bisect', 'statistics', 'uuid',
             'hashlib', 'base64', 'struct', 'traceback', 'warnings',
             'logging', 'argparse', 'difflib', 'fnmatch', 'glob', 'csv',
             'sqlite3', 'socket', 'urllib.parse', 'urllib.request',
             'unittest', 'unittest.mock', 'asyncio', 'concurrent.futures',
             'zipfile', 'tarfile', 'gzip', 'html', 'inspect', 'ast',
             'tokenize', 'weakref', 'numbers', 'pickle', 'shlex', 'stat',
             'platform', 'signal', 'locale', 'calendar', 'secrets')

  #  The most imports offered for a name.
  MOST = 12

  #  Fallback Variables

  #  Private Variables
  __library_names__ = None
  __cute_names__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findImports(cls, name: str, path: Optional[str],
                  symbols: Iterable[Symbol],
                  environment: Optional[EnvironmentIndex] = None
                  ) -> List[str]:
    """Gives the imports that would bind a name in a file, by its path,
    or None for a file not saved yet, with the symbols of the index of
    the folder; the project's first; then, where the environment of the
    project is scanned, those of its environment, see 'findInstalled';
    else cutienator's, the library's and the module, as CutiePy's own
    Python finds them; each once, at most 'MOST'."""
    found = []  # type: List[str]
    for symbol in symbols:
      if symbol[0] == name and symbol[1] in ('class', 'function') and (
          path is None or os.path.abspath(symbol[2]) != os.path.abspath(
              path)):
        found.append(cls.writeFrom(path, symbol[2], name))
    if environment is not None and environment.isReady():
      found += cls.findInstalled(name, environment)
      return cls._unique(found)[:cls.MOST]
    for module in cls._findCuteNames().get(name, ()):
      found.append('from %s import %s' % (module, name))
    for module in cls._findLibraryNames().get(name, ()):
      found.append('from %s import %s' % (module, name))
    if cls.isModule(name):
      found.append('import %s' % name)
    return cls._unique(found)

  @staticmethod
  def _unique(found: List[str]) -> List[str]:
    """Gives the imports each once, in their order."""
    unique = []  # type: List[str]
    for statement in found:
      if statement not in unique:
        unique.append(statement)
    return unique

  @staticmethod
  def findInstalled(name: str, environment: EnvironmentIndex
                    ) -> List[str]:
    """Gives the imports of a name from the environment of a project:
    a module of the name; then from the modules that offer it, those at
    the top of a package before those one step in; among each, the
    modules of the library of 'LIBRARY' first, then the packages
    installed, then the rest of the library."""
    module = []
    if environment.hasModule(name) and '.' not in name:
      module.append('import %s' % name)
    places = []
    for statement in environment.findImports(name):
      if statement.startswith('from '):
        places.append(statement.split()[1])
    common = set(ImportFinder.LIBRARY)

    def rank(place: str) -> Tuple[int, int]:
      """Orders a module offering the name; see above."""
      if place in common:
        return place.count('.'), 0
      library = environment.isLibrary(place.split('.')[0])
      return place.count('.'), 2 if library else 1

    places.sort(key=rank)
    return module + ['from %s import %s' % (place, name)
                     for place in places]

  @classmethod
  def writeFrom(cls, path: Optional[str], target: str, name: str) -> str:
    """Gives the import of a name defined in a file, the target, into a
    file at a path: from the nearest package of the target whose
    '__init__.py' imports the name, else from the target; relative where
    the two files are in one package. A package the file is in is passed
    over: its own package would import it back."""
    source = cls.findModuleName(target)
    inside = set() if path is None else set(cls.findPackages(path))
    for package in cls.findPackages(target):
      if package in inside:
        break
      if name in cls._readImported(os.path.join(package, '__init__.py')):
        source = cls.findModuleName(os.path.join(package, '__init__.py'))
        break
    if path is not None:
      here = cls.findModuleName(path)
      if os.path.basename(path) != '__init__.py':
        here = here[:-1]
      common = 0
      while common < min(len(here), len(source)) and (
          here[common] == source[common]):
        common += 1
      if common:
        dots = '.' * (len(here) - common + 1)
        return 'from %s%s import %s' % (dots, '.'.join(source[common:]),
                                        name)
    return 'from %s import %s' % ('.'.join(source), name)

  @classmethod
  def addImport(cls, text: str, statement: str) -> str:
    """
    Gives a text of Python with an import of 'findImports' written in,
    see the class.

    Raises
    ------

    SyntaxError
      The text is not whole Python.
    """
    tree = ast.parse(text)
    lines = text.split('\n')
    found = re.match(r'from (\S+) import (\w+)$', statement)
    imports = [node for node in tree.body
               if isinstance(node, (ast.Import, ast.ImportFrom))]
    if found is not None:
      module, name = found.groups()
      level = len(module) - len(module.lstrip('.'))
      for node in imports:
        if isinstance(node, ast.ImportFrom) and node.level == level and (
            node.module or '') == module.lstrip('.') and (
            node.lineno == node.end_lineno) and node.module != '__future__':
          held = lines[node.lineno - 1]
          names = [held[a.col_offset:a.end_col_offset]
                   for a in node.names] if sys.version_info >= (3, 10) else [
              a.name + (' as %s' % a.asname if a.asname else '')
              for a in node.names]
          if name in names:
            return text
          names = sorted(names + [name], key=str.lower)
          lines[node.lineno - 1] = '%sfrom %s import %s' % (
              held[:node.col_offset], module, ', '.join(names))
          return '\n'.join(lines)
    if imports:
      at = imports[-1].end_lineno
    else:
      at = 0
      body = tree.body
      if body and isinstance(body[0], ast.Expr) and isinstance(
          body[0].value, ast.Constant) and isinstance(body[0].value.value,
                                                      str):
        at = body[0].end_lineno
      while at < len(lines) and lines[at].startswith('#'):
        at += 1
    lines.insert(at, statement)
    return '\n'.join(lines)
