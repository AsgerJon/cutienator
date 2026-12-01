"""EnvironmentScan reads what an environment of Python can import, run by
that environment's own Python: 'python _environment_scan.py [SKIP...]'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import json
import os
import pkgutil
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional


class EnvironmentScan:
  """
  Reads what the Python running it can import, as a program of its own
  with Python's standard library alone, so that it runs in the
  environment of a project, whatever Python that is, and runs none of
  the code it reads:

  - the modules at the top of each folder of 'sys.path', except the
    folders given (those of the project, whose code CutiePy reads
    itself; an environment in the project, as '.venv', is read) and the
    folder of this program, and the names of Python's own library;
  - the package installed that gives each module, as pip names it, and
    its version, and what each package needs;
  - the public names of each module, read from its source without
    running it: its '__all__' where it lists one, else the classes,
    functions and names it defines or imports at its top; and those of
    the modules one step inside a package.

  It writes them as JSON to its output; see 'EnvironmentIndex'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def readNames(path: str) -> Optional[List[str]]:
    """Gives the public names of a file of Python, read without running
    it: its '__all__' where it lists one, else the names its top binds
    that begin with no '_'; None where it cannot be read."""
    try:
      with open(path, 'rb') as file:
        tree = ast.parse(file.read())
    except (OSError, SyntaxError, ValueError):
      return None
    listed, bound = None, []
    for node in tree.body:
      if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                           ast.ClassDef)):
        bound.append(node.name)
      elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
        targets = node.targets if isinstance(node, ast.Assign) else [
            node.target]
        for target in targets:
          if not isinstance(target, ast.Name):
            continue
          if target.id == '__all__':
            found = EnvironmentScan.readStrings(node.value)
            if found is not None:
              if isinstance(node, ast.AugAssign) and listed is not None:
                listed = listed + found
              else:
                listed = found
          else:
            bound.append(target.id)
      elif isinstance(node, ast.ImportFrom):
        for alias in node.names:
          if alias.name != '*':
            bound.append(alias.asname or alias.name)
      elif isinstance(node, ast.Import):
        for alias in node.names:
          if alias.asname:
            bound.append(alias.asname)
    if listed is not None:
      return [name for name in listed if name.isidentifier()]
    return sorted({name for name in bound if not name.startswith('_')})

  @staticmethod
  def readStrings(node: Any) -> Optional[List[str]]:
    """Gives the texts a list or a tuple of texts in code holds, or
    None where it is something else."""
    if not isinstance(node, (ast.List, ast.Tuple)):
      return None
    found = []
    for item in node.elts:
      value = getattr(item, 'value', getattr(item, 's', None))
      if not isinstance(value, str):
        return None
      found.append(value)
    return found

  @classmethod
  def readModule(cls, folder: str, name: str, package: bool,
                 depth: int) -> Dict[str, Any]:
    """Gives the public names of a module of a folder, and, for a
    package and a depth left, those of its modules."""
    if package:
      root = os.path.join(folder, name)
      source = os.path.join(root, '__init__.py')
    else:
      root, source = None, os.path.join(folder, name + '.py')
    names = cls.readNames(source) if os.path.isfile(source) else None
    made = {'names': (names or [])[:cls.MOST_NAMES],
            'package': package}
    if package and depth > 0:
      inner = {}
      for found in sorted(pkgutil.iter_modules([root]),
                          key=lambda each: each[1])[:cls.MOST_INNER]:
        if found[1].startswith('_') or found[1] in ('tests', 'test'):
          continue
        inner[found[1]] = cls.readModule(root, found[1], found[2],
                                         depth - 1)['names']
      made['inner'] = inner
    return made

  @staticmethod
  def readDistributions() -> Dict[str, Any]:
    """Gives the packages installed, as pip names them: the version, the
    modules each gives, and what each needs."""
    try:
      from importlib import metadata
    except ImportError:
      return {}
    found = {}
    for distribution in metadata.distributions():
      name = distribution.metadata['Name']
      if not name or name in found:
        continue
      tops = []
      text = distribution.read_text('top_level.txt')
      if text:
        tops = [line.strip() for line in text.splitlines() if line.strip()]
      else:
        for path in distribution.files or ():
          parts = str(path).replace('\\', '/').split('/')
          head = parts[0]
          if head.endswith(('.dist-info', '.egg-info', '.data')) or (
              head in ('..', '__pycache__', 'bin', 'share')):
            continue
          if len(parts) == 1:
            if head.endswith('.py'):
              tops.append(head[:-3])
            elif head.endswith(('.so', '.pyd')):
              tops.append(head.split('.')[0])
          else:
            tops.append(head)
      found[name] = {'version': distribution.version,
                     'modules': sorted(set(tops)),
                     'requires': list(distribution.requires or ())}
    return found

  @classmethod
  def scan(cls, skipped: List[str]) -> Dict[str, Any]:
    """Gives what this Python can import, the folders skipped left
    out; see the class."""
    here = os.path.dirname(os.path.abspath(__file__))
    skipped = [os.path.normcase(os.path.abspath(path))
               for path in list(skipped) + [here]]
    distributions = cls.readDistributions()
    owners = {}
    for name, distribution in distributions.items():
      for module in distribution['modules']:
        owners.setdefault(module, name)
    modules, folders = {}, []
    for folder in sys.path:
      if not folder or not os.path.isdir(folder):
        continue
      normal = os.path.normcase(os.path.abspath(folder))
      if normal in skipped or folder in folders:
        continue
      folders.append(folder)
      for found in pkgutil.iter_modules([folder]):
        name = found[1]
        if name in modules or name.startswith('_'):
          continue
        made = cls.readModule(folder, name, found[2], 1)
        made['distribution'] = owners.get(name)
        modules[name] = made
    library = sorted(getattr(sys, 'stdlib_module_names', ()) or
                     sys.builtin_module_names)
    return {'python': sys.executable,
            'version': '%d.%d.%d' % sys.version_info[:3],
            'folders': folders, 'library': library,
            'modules': modules, 'distributions': distributions}

  @classmethod
  def main(cls, arguments: List[str]) -> int:
    """Writes what this Python can import as JSON, the folders given
    left out."""
    json.dump(cls.scan(arguments), sys.stdout)
    return 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The most names kept of a module, and modules read in a package.
  MOST_NAMES = 3000
  MOST_INNER = 300

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables


if __name__ == '__main__':
  sys.exit(EnvironmentScan.main(sys.argv[1:]))
