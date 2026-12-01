"""EnvironmentIndex knows what the environment of a project can import:
its modules, the packages installed that give them, and their names."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import subprocess
import threading
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class EnvironmentIndex:
  """
  What the Python a project runs with can import, as 'EnvironmentScan'
  reads it, run by that Python with the environment of the project's
  runs (so a 'PYTHONPATH' counts), its own folders left out:

  - 'hasModule' tells whether a module can be imported, at the top or
    dotted; 'findImports' gives the imports that would bind a name from
    a module installed ('from numpy import array'); 'findNames' gives
    the public names of a module, for completion after its name;
  - 'findDistribution' gives the package installed, as pip names it,
    that gives a module, and 'getDistributions' all of them with their
    versions, for 'DependencyFinder'.

  'refresh' scans again in a thread of its own, at most once at a
  time, 'isScanning' telling it; a scan is kept in the project, in
  '.cutiepy/environment.json', and taken again while the Python and
  the folders it reads are as they were, see 'findStamp'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findStamp(python: str, folders: List[str]) -> List[float]:
    """Gives what tells a scan is still true: when the Python and each
    folder it read were last changed, as installing a package changes
    the folder it goes into."""
    stamps = []
    for path in [python] + list(folders):
      try:
        stamps.append(round(os.stat(path).st_mtime, 3))
      except OSError:
        stamps.append(-1.0)
    return stamps

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SCAN = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      '_environment_scan.py')
  #  The seconds a scan may take.
  TIMEOUT = 300

  #  Fallback Variables

  #  Private Variables
  __index_root__ = None
  __index_record__ = None
  __index_names__ = None
  __index_thread__ = None
  __index_failure__ = None
  __index_failed__ = None
  __index_lock__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """Gives the file a scan is kept in."""
    return os.path.join(self.__index_root__, '.cutiepy',
                        'environment.json')

  def isReady(self) -> bool:
    """Tells whether a scan is there to answer from."""
    return self.__index_record__ is not None

  def isScanning(self) -> bool:
    """Tells whether a scan runs."""
    thread = self.__index_thread__
    return thread is not None and thread.is_alive()

  def getFailure(self) -> Optional[str]:
    """Gives why the last scan failed, or None."""
    return self.__index_failure__

  def getPython(self) -> Optional[str]:
    """Gives the Python scanned, or None before a scan."""
    record = self.__index_record__
    return None if record is None else record['python']

  def getVersion(self) -> Optional[str]:
    """Gives the version of the Python scanned, as '3.12.4'."""
    record = self.__index_record__
    return None if record is None else record['version']

  def getModules(self) -> List[str]:
    """Gives the modules at the top that can be imported, Python's own
    library too."""
    record = self.__index_record__ or {}
    names = set(record.get('modules', {})) | set(record.get('library', ()))
    return sorted(names)

  def isLibrary(self, name: str) -> bool:
    """Tells whether a module at the top is of Python's own library."""
    record = self.__index_record__ or {}
    return name in record.get('library', ())

  def hasModule(self, dotted: str) -> Optional[bool]:
    """Tells whether a module can be imported, at the top or one step
    in, as 'numpy.linalg'; None before a scan."""
    record = self.__index_record__
    if record is None:
      return None
    top, _, rest = dotted.partition('.')
    if top in record['library'] and top not in record['modules']:
      return True
    found = record['modules'].get(top)
    if found is None:
      return False
    if not rest:
      return True
    return rest.split('.')[0] in found.get('inner', {})

  def findNames(self, dotted: str) -> Optional[List[str]]:
    """Gives the public names of a module, at the top or one step in;
    None where the scan does not know it."""
    record = self.__index_record__ or {}
    top, _, rest = dotted.partition('.')
    found = record.get('modules', {}).get(top)
    if found is None:
      return None
    if not rest:
      return list(found['names']) + sorted(found.get('inner', {}))
    inner = found.get('inner', {})
    return list(inner[rest]) if rest in inner else None

  def findImports(self, name: str) -> List[str]:
    """Gives the imports from modules installed that would bind a name:
    a module of the name; from the top of a package that offers it,
    else from the module in it that does; packages of no installed
    package, as Python's own library, last."""
    names = self.__index_names__ or {}
    found = []
    record = self.__index_record__ or {}
    if name in record.get('modules', {}) and not self.isLibrary(name):
      found.append('import %s' % name)
    for module in names.get(name, ()):
      found.append('from %s import %s' % (module, name))
    return found

  def findDistribution(self, module: str) -> Optional[str]:
    """Gives the package installed, as pip names it, that gives a module
    at the top, or None."""
    record = self.__index_record__ or {}
    found = record.get('modules', {}).get(module.partition('.')[0])
    return None if found is None else found.get('distribution')

  def getDistributions(self) -> Dict[str, Dict[str, Any]]:
    """Gives the packages installed, each with its version, the modules
    it gives and what it needs."""
    record = self.__index_record__ or {}
    return dict(record.get('distributions', {}))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, root: str) -> None:
    """The index of the environment of the project of a folder, read
    from the scan kept there, if any; see 'refresh'."""
    self.__index_root__ = os.path.normpath(os.path.abspath(root))
    self.__index_lock__ = threading.Lock()
    self._readKept()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readKept(self) -> None:
    """Takes the scan kept in the project, if it can be read."""
    try:
      with open(self.getPath(), encoding='utf-8') as file:
        record = json.load(file)
    except (OSError, ValueError):
      return
    if isinstance(record, dict) and 'modules' in record:
      self._take(record)

  def _take(self, record: Dict[str, Any]) -> None:
    """Answers from a scan from now on: the modules each name is in."""
    names = {}  # type: Dict[str, List[str]]
    library = set(record.get('library', ()))
    ordered = sorted(record['modules'].items(),
                     key=lambda item: (item[0] in library, item[0]))
    for top, module in ordered:
      for name in module['names']:
        names.setdefault(name, []).append(top)
      for inner, listed in sorted(module.get('inner', {}).items()):
        for name in listed:
          places = names.setdefault(name, [])
          if top not in places:
            places.append('%s.%s' % (top, inner))
    with self.__index_lock__:
      self.__index_record__, self.__index_names__ = record, names

  def isStale(self, python: str) -> bool:
    """Tells whether the scan is missing, of another Python, or older
    than the folders it read."""
    record = self.__index_record__
    if record is None or record.get('asked') != python:
      return True
    return record.get('stamp') != self.findStamp(python,
                                                 record.get('folders', []))

  def refresh(self, python: str, environment: Dict[str, str],
              wait: bool = False, force: bool = False,
              skipped: Optional[List[str]] = None) -> bool:
    """
    Scans the environment of a Python again, where the scan is stale or
    'force' asks, in a thread of its own, or here with 'wait'; tells
    whether a scan was started. The folders of the project's own code
    are left out: those 'skipped', else the folder of the project. A
    scan that failed is not tried again for the same Python unless
    'force' asks.
    """
    if self.isScanning() or not (force or self.isStale(python)):
      return False
    if not force and self.__index_failed__ == python:
      return False
    folders = list(skipped or [self.__index_root__])
    thread = threading.Thread(target=self._scan,
                              args=(python, environment, folders),
                              name='CutiePy environment scan', daemon=True)
    self.__index_thread__ = thread
    thread.start()
    if wait:
      thread.join()
    return True

  def _scan(self, python: str, environment: Dict[str, str],
            skipped: List[str]) -> None:
    """Runs the scan, and keeps it in the project."""
    started = time.monotonic()
    try:
      done = subprocess.run(
          [python, self.SCAN] + skipped, capture_output=True,
          timeout=self.TIMEOUT, env=environment,
          cwd=os.path.dirname(self.SCAN))
    except (OSError, subprocess.TimeoutExpired) as refusal:
      self.__index_failure__ = 'The scan of %s failed: %s' % (python,
                                                              refusal)
      self.__index_failed__ = python
      return
    if done.returncode:
      self.__index_failure__ = 'The scan of %s failed: %s' % (
          python, done.stderr.decode('utf-8', 'replace').strip()[-400:])
      self.__index_failed__ = python
      return
    try:
      record = json.loads(done.stdout.decode('utf-8'))
    except ValueError as refusal:
      self.__index_failure__ = 'The scan of %s gave no JSON: %s' % (
          python, refusal)
      self.__index_failed__ = python
      return
    record['asked'] = python
    record['stamp'] = self.findStamp(python, record['folders'])
    record['seconds'] = round(time.monotonic() - started, 2)
    self.__index_failure__ = self.__index_failed__ = None
    self._take(record)
    try:
      os.makedirs(os.path.dirname(self.getPath()), exist_ok=True)
      with open(self.getPath(), 'w', encoding='utf-8') as file:
        json.dump(record, file)
    except OSError:
      pass  # Kept in memory; scanned again at the next start.
