"""DependencyFinder finds the packages a project's code imports, and what
its requirements.txt and environment.yml say of them, and writes them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import os
import re
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Iterable, List, Optional, Tuple

  from ._environment_index import EnvironmentIndex

  Row = Dict[str, Any]


class DependencyFinder:
  """
  The packages a project needs, from three sides:

  - its code: the modules at the top its files of Python import, the
    project's own and Python's library left out, see 'readImports';
  - its environment, see 'EnvironmentIndex': the package installed that
    gives each module, as pip names it, and its version; a module none
    gives is missing, and the package guessed from its name, as 'PIL'
    for 'pillow', see 'PIP_NAMES';
  - its files: what 'requirements.txt' lists, and 'environment.yml' under
    'dependencies' and 'pip', see 'readRequirements' and
    'readEnvironmentFile'.

  'findRows' joins them, a row for each package, see 'ROW';
  'writeRequirements' and 'writeEnvironment' write the files from them,
  those already listed kept as they are written. 'writeContext' tells
  a language model the packages and their public names, as many as a
  budget of letters has room for.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def normalize(name: str) -> str:
    """Gives the name of a package as pip compares names (PEP 503)."""
    return re.sub(r'[-_.]+', '-', name).lower()

  @staticmethod
  def readModulesOf(text: str) -> List[str]:
    """Gives the modules at the top a text of Python imports, not those
    imported relative; none where it is no Python."""
    try:
      tree = ast.parse(text)
    except (SyntaxError, ValueError):
      return []
    found = []
    for node in ast.walk(tree):
      if isinstance(node, ast.Import):
        found += [alias.name.split('.')[0] for alias in node.names]
      elif isinstance(node, ast.ImportFrom) and not node.level and (
          node.module):
        found.append(node.module.split('.')[0])
    return found

  @classmethod
  def findOwnModules(cls, folders: Iterable[str]) -> List[str]:
    """Gives the modules the project's own folders hold at their top:
    files of Python and folders."""
    own = set()
    for folder in folders:
      if not os.path.isdir(folder):
        continue
      for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if name.endswith('.py'):
          own.add(name[:-3])
        elif os.path.isdir(path) and name.isidentifier():
          own.add(name)
    return sorted(own)

  @classmethod
  def readImports(cls, files: Iterable[str], folders: Iterable[str]
                  ) -> Dict[str, List[str]]:
    """Gives the modules the files of Python of a project import, each
    with the files that import it; the project's own modules, those its
    folders hold, left out."""
    own = set(cls.findOwnModules(folders))
    found = {}  # type: Dict[str, List[str]]
    for count, path in enumerate(files):
      if count >= cls.MOST_FILES:
        break
      if not path.endswith('.py'):
        continue
      try:
        with open(path, encoding='utf-8', errors='replace') as file:
          text = file.read()
      except OSError:
        continue
      for module in set(cls.readModulesOf(text)):
        if module not in own and module != '__future__':
          found.setdefault(module, []).append(path)
    return found

  @classmethod
  def readRequirements(cls, path: Optional[str]) -> Dict[str, str]:
    """Gives the packages a file of requirements of pip lists, each by
    its name as pip compares it, with its line as written."""
    found = {}
    if not path or not os.path.isfile(path):
      return found
    with open(path, encoding='utf-8') as file:
      for line in file:
        written = line.split('#', 1)[0].strip()
        if not written or written.startswith('-'):
          continue
        name = re.match(r'[A-Za-z0-9][\w.-]*', written)
        if name is not None:
          found[cls.normalize(name.group())] = written
    return found

  @classmethod
  def readEnvironmentFile(cls, path: Optional[str]
                          ) -> Tuple[Dict[str, str], Dict[str, str]]:
    """Gives the packages an 'environment.yml' lists under
    'dependencies', and those under its 'pip', each by its name as pip
    compares it, with its line as written; Python and pip left out."""
    conda, pip = {}, {}  # type: Dict[str, str], Dict[str, str]
    if not path or not os.path.isfile(path):
      return conda, pip
    inside, inPip, pipIndent = False, False, 0
    with open(path, encoding='utf-8') as file:
      for raw in file:
        line = raw.split('#', 1)[0].rstrip()
        if not line.strip():
          continue
        indent = len(line) - len(line.lstrip())
        if indent == 0:
          inside = line.startswith('dependencies:')
          inPip = False
          continue
        if not inside:
          continue
        item = line.strip()
        if not item.startswith('-'):
          continue
        item = item[1:].strip().strip('\'"')
        if item.startswith('pip:'):
          inPip, pipIndent = True, indent
          continue
        if inPip and indent <= pipIndent:
          inPip = False
        name = re.match(r'[A-Za-z0-9][\w.-]*', item)
        if name is None:
          continue
        key = cls.normalize(name.group())
        if not inPip and key in ('python', 'pip'):
          continue
        (pip if inPip else conda)[key] = item
    return conda, pip

  @classmethod
  def guessPackage(cls, module: str) -> str:
    """Gives the name pip knows the package of a module by, guessed
    where it differs from the module's, else the module's."""
    return cls.PIP_NAMES.get(module, module)

  @classmethod
  def findRows(cls, imports: Dict[str, List[str]],
               index: Optional[EnvironmentIndex],
               requirements: Optional[str],
               environment: Optional[str]) -> List[Row]:
    """
    Gives a row for each package the project imports or its files list,
    see 'ROW', sorted by package; the modules of Python's library left
    out.
    """
    listed = cls.readRequirements(requirements)
    conda, pip = cls.readEnvironmentFile(environment)
    ready = index is not None and index.isReady()
    distributions = index.getDistributions() if ready else {}
    versions = {cls.normalize(name): (name, info['version'])
                for name, info in distributions.items()}
    rows = {}  # type: Dict[str, Row]
    for module, files in sorted(imports.items()):
      if module in getattr(sys, 'stdlib_module_names', ()) or (
          ready and index.isLibrary(module)):
        continue
      owner = index.findDistribution(module) if ready else None
      installed = owner is not None or (ready and bool(index.hasModule(
          module)))
      package = owner or cls.guessPackage(module)
      key = cls.normalize(package)
      row = rows.setdefault(key, cls._newRow(package))
      row['modules'].append(module)
      row['files'] += files
      row['installed'] = row['installed'] or installed
    for key in list(listed) + list(conda) + list(pip):
      if key in rows:
        continue
      name = versions.get(key, (key, None))[0]
      rows[key] = cls._newRow(name)
      rows[key]['installed'] = key in versions
    for key, row in rows.items():
      row['version'] = versions.get(key, (None, None))[1]
      row['requirements'] = listed.get(key)
      row['environment'] = conda.get(key) or pip.get(key)
      row['installed'] = row['installed'] or key in versions
    return [rows[key] for key in sorted(rows)]

  @staticmethod
  def _newRow(package: str) -> Row:
    """Gives a row of a package not filled in yet."""
    return {'package': package, 'modules': [], 'files': [],
            'version': None, 'installed': False, 'requirements': None,
            'environment': None}

  @staticmethod
  def describe(row: Row) -> str:
    """Tells the state of a row in a few words: missing, not listed, or
    listed."""
    if not row['installed']:
      return 'not installed'
    if not row['modules']:
      return 'listed, not imported'
    if not row['requirements'] and not row['environment']:
      return 'not listed'
    return 'listed'

  @classmethod
  def writeSpec(cls, row: Row, pin: str) -> str:
    """Gives a package as a line of requirements: the version installed
    after 'pin', '>=' or '==', or the name alone for ''."""
    if pin and row['version']:
      return '%s%s%s' % (row['package'], pin, row['version'])
    return row['package']

  @classmethod
  def writeRequirements(cls, rows: List[Row], pin: str = '>=') -> str:
    """Gives the text of a 'requirements.txt' of the packages of the
    rows: each line already listed kept as written, each other package
    by 'writeSpec'."""
    lines = ['# The packages of pip the project needs, written by '
             'CutiePy from', '# what its code imports; one a line.']
    for row in rows:
      lines.append(row['requirements'] or cls.writeSpec(row, pin))
    return '\n'.join(lines) + '\n'

  @classmethod
  def writeEnvironment(cls, name: str, python: str, rows: List[Row],
                       pin: str = '>=', path: Optional[str] = None) -> str:
    """Gives the text of an 'environment.yml' of the packages of the
    rows, from conda-forge alone: Python and pip, each package listed
    already as written, under 'pip' where it was there; one listed in
    'requirements.txt' as written there; each other one by its name on
    conda-forge, see 'CONDA_NAMES'."""
    conda, pip = cls.readEnvironmentFile(path)
    lines = ['name: %s' % name, 'channels:', '  - conda-forge',
             '  - nodefaults', 'dependencies:', '  - python=%s' % python,
             '  - pip']
    under = []
    for row in rows:
      key = cls.normalize(row['package'])
      if key in pip:
        under.append(pip[key])
      elif key in conda:
        lines.append('  - %s' % conda[key])
      elif row['requirements']:
        lines.append('  - %s' % row['requirements'])
      else:
        named = dict(row, package=cls.CONDA_NAMES.get(
            key, row['package'].lower()))
        spec = cls.writeSpec(named, pin).replace('==', '=')
        lines.append('  - %s' % spec)
    if under:
      lines.append('  - pip:')
      lines += ['    - %s' % spec for spec in under]
    return '\n'.join(lines) + '\n'

  @classmethod
  def writeContext(cls, rows: List[Row], index: EnvironmentIndex,
                   budget: int, full: bool) -> str:
    """
    Gives what a language model is shown of the packages the project
    imports that are installed: for each, its version and the public
    names of each module of it imported, its '__all__'; with 'full', for
    a bigger model, those of the modules one step in too. At most
    'budget' letters, the packages imported by the most files first;
    '' where none is installed or the budget has no room.
    """
    used = [row for row in rows if row['modules'] and row['installed']]
    used.sort(key=lambda row: (-len(set(row['files'])), row['package']))
    lines = ['# The packages this project imports, installed in its',
             '# environment, and the names each offers.']
    for row in used:
      lines.append('# %s %s' % (row['package'], row['version'] or ''))
      for module in row['modules']:
        names = [name for name in index.findNames(module) or []
                 if not index.hasModule('%s.%s' % (module, name))]
        shown = names if full else names[:cls.FEW_NAMES]
        if shown:
          lines.append('from %s import %s' % (module, ', '.join(shown)))
        if not full:
          continue
        for inner in sorted(set(index.findNames(module) or []) - set(names)):
          listed = index.findNames('%s.%s' % (module, inner)) or []
          if listed:
            lines.append('from %s.%s import %s' % (
                module, inner, ', '.join(listed[:cls.FEW_NAMES])))
    text = '\n'.join(lines) + '\n'
    if len(lines) <= 2:
      return ''
    if len(text) > budget:
      cut = text[:budget]
      text = cut[:cut.rfind('\n') + 1]
    return text if text.count('\n') > 2 else ''

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The keys of a row: 'package', its name as pip knows it; 'modules',
  #  those of it the code imports; 'files', the files that import them;
  #  'version', the one installed, or None; 'installed'; 'requirements'
  #  and 'environment', its line in those files as written, or None.
  ROW = ('package', 'modules', 'files', 'version', 'installed',
         'requirements', 'environment')
  #  The most files of a project read, and names of a module shown to a
  #  small model.
  MOST_FILES = 5000
  FEW_NAMES = 40
  #  The packages pip knows by another name than their module's.
  PIP_NAMES = {
      'PIL': 'pillow', 'cv2': 'opencv-python', 'sklearn': 'scikit-learn',
      'skimage': 'scikit-image', 'yaml': 'pyyaml', 'bs4': 'beautifulsoup4',
      'dateutil': 'python-dateutil', 'dotenv': 'python-dotenv',
      'jwt': 'PyJWT', 'serial': 'pyserial', 'usb': 'pyusb',
      'Crypto': 'pycryptodome', 'attr': 'attrs', 'docx': 'python-docx',
      'pptx': 'python-pptx', 'fitz': 'pymupdf', 'OpenGL': 'PyOpenGL',
      'wx': 'wxPython', 'gi': 'PyGObject', 'zmq': 'pyzmq',
      'magic': 'python-magic', 'Levenshtein': 'python-Levenshtein',
      'google.protobuf': 'protobuf', 'mpl_toolkits': 'matplotlib',
      'pkg_resources': 'setuptools', 'win32api': 'pywin32',
      'MySQLdb': 'mysqlclient', 'psycopg2': 'psycopg2-binary',
  }
  #  The packages conda-forge knows by another name than pip.
  CONDA_NAMES = {
      'torch': 'pytorch', 'opencv-python': 'opencv',
      'psycopg2-binary': 'psycopg2', 'pyqt5': 'pyqt', 'pymupdf': 'pymupdf',
      'tables': 'pytables', 'msgpack': 'msgpack-python',
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
