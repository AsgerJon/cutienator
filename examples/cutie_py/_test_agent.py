"""TestAgent runs the tests of a project for CutiePy, run by the project's
own Python: 'python _test_agent.py ROOT EVENTS [--coverage] [TEST...]'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import dis
import importlib
import importlib.util
import json
import os
import sys
import tempfile
import threading
import time
import traceback
import unittest
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Set, Tuple


class TestAgent:
  """
  Runs the tests of a project, as a program of its own with Python's
  standard library alone, so that it runs in the environment of the
  project, whatever Python that is, and writes what happens to a file
  of events, a line of JSON each, which CutiePy reads as they come; see
  'TestResults'. What the tests print goes where it goes when they run
  by themselves.

  It runs them with pytest where the environment has pytest, else with
  Python's unittest: the files named 'test_*.py' or '*_test.py' under
  the root, each imported from the folder above its packages, as pytest
  does. A test is named as pytest names it, 'tests/test_x.py::TestX::
  test_y', and one or more such names, or files, run only those.

  With '--coverage' it measures what the run runs of the files under
  the root: with coverage.py where the environment has it, the lines
  and the branches; else by a tracer of its own, the lines alone.

  The events: 'start' (the runner, the kind of coverage); 'collected'
  (each test with its file, line and name); 'result' (each test's
  outcome, 'passed', 'failed', 'error' or 'skipped', its time, its
  message and where it failed); 'coverage' (each file's lines that can
  run, those that did not, and the branches never taken); 'done'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findExecutable(path: str) -> Set[int]:
    """Gives the lines of a file of Python that hold code that runs, as
    its code objects tell."""
    try:
      with open(path, 'rb') as file:
        code = compile(file.read(), path, 'exec')
    except (OSError, SyntaxError, ValueError):
      return set()
    found, waiting = set(), [code]
    while waiting:
      current = waiting.pop()
      for _, line in dis.findlinestarts(current):
        if line is not None and line > 0:
          found.add(line)
      waiting += [item for item in current.co_consts
                  if hasattr(item, 'co_code')]
    return found

  @staticmethod
  def findDefinition(path: str, className: str,
                     methodName: str) -> int:
    """Gives the line of a method of a class in a file, read from its
    source; that of the class where the method is not in it; 1 where
    neither is."""
    try:
      with open(path, 'rb') as file:
        tree = ast.parse(file.read())
    except (OSError, SyntaxError, ValueError):
      return 1
    for node in ast.walk(tree):
      if isinstance(node, ast.ClassDef) and node.name == className:
        for item in node.body:
          if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and (
              item.name == methodName):
            return item.lineno
        return node.lineno
    return 1

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The folders never searched for tests nor measured.
  SKIPPED = ('.git', '.hg', '.svn', '.venv', 'venv', 'env', '.env',
             '__pycache__', 'node_modules', 'build', 'dist', '.tox',
             '.nox', '.mypy_cache', '.pytest_cache', '.cutiepy',
             'site-packages', '.idea', '.eggs')

  #  Fallback Variables

  #  Private Variables
  __agent_root__ = None
  __agent_events__ = None
  __agent_lock__ = None
  __agent_counts__ = None
  __traced_lines__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, root: str, events: str) -> None:
    """An agent running the tests under a root, writing to a file of
    events."""
    self.__agent_root__ = os.path.abspath(root)
    self.__agent_events__ = open(events, 'a', encoding='utf-8')
    self.__agent_lock__ = threading.Lock()
    self.__agent_counts__ = {}
    self.__traced_lines__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def emit(self, event: str, **fields: Any) -> None:
    """Writes an event, a line of JSON, at once."""
    fields['event'] = event
    with self.__agent_lock__:
      self.__agent_events__.write(json.dumps(fields) + '\n')
      self.__agent_events__.flush()

  def _relative(self, path: str) -> str:
    """Gives a path from the root, with '/' between folders."""
    return os.path.relpath(path, self.__agent_root__).replace(os.sep, '/')

  def _isMeasured(self, path: str) -> bool:
    """Tells whether a file is the project's: under the root, in no
    folder of 'SKIPPED', and not this program."""
    path = os.path.abspath(path)
    if not path.startswith(self.__agent_root__ + os.sep) or path == (
        os.path.abspath(__file__)):
      return False
    parts = self._relative(path).split('/')
    return not any(part in self.SKIPPED for part in parts[:-1])

  def count(self, outcome: str) -> None:
    """Counts an outcome."""
    counts = self.__agent_counts__
    counts[outcome] = counts.get(outcome, 0) + 1

  def findTestFiles(self) -> List[str]:
    """Gives the files of tests under the root, as pytest finds them by
    default: 'test_*.py' and '*_test.py'."""
    found = []
    for folder, names, files in os.walk(self.__agent_root__):
      names[:] = sorted(name for name in names
                        if name not in self.SKIPPED
                        and not name.startswith('.'))
      for name in sorted(files):
        if name.endswith('.py') and (name.startswith('test_') or (
            name.endswith('_test.py'))):
          found.append(os.path.join(folder, name))
    return found

  @staticmethod
  def importFile(path: str) -> Any:
    """Imports a file of tests as pytest does: from the folder above the
    packages it is in, put first on the path, by its dotted name."""
    folder = os.path.dirname(os.path.abspath(path))
    parts = [os.path.splitext(os.path.basename(path))[0]]
    while os.path.isfile(os.path.join(folder, '__init__.py')):
      parts.insert(0, os.path.basename(folder))
      folder = os.path.dirname(folder)
    if folder not in sys.path:
      sys.path.insert(0, folder)
    return importlib.import_module('.'.join(parts))

  def _startTracer(self) -> None:
    """Starts the tracer of lines, for coverage without coverage.py."""
    traced = self.__traced_lines__
    measured = {}

    def trace(frame: Any, event: str, arg: Any) -> Any:
      """Notes each line run of a file of the project."""
      path = frame.f_code.co_filename
      wanted = measured.get(path)
      if wanted is None:
        wanted = measured[path] = self._isMeasured(path)
      if not wanted:
        return None
      traced.setdefault(path, set()).add(frame.f_lineno)

      def local(frame: Any, event: str, arg: Any) -> Any:
        """Notes the lines of a frame."""
        if event == 'line':
          traced.setdefault(path, set()).add(frame.f_lineno)
        return local

      return local

    threading.settrace(trace)
    sys.settrace(trace)

  def _reportTraced(self) -> None:
    """Writes the coverage the tracer found: the lines of each file run
    that could run and did not."""
    sys.settrace(None)
    threading.settrace(None)
    files = {}
    for path, ran in sorted(self.__traced_lines__.items()):
      executable = self.findExecutable(path)
      if not executable:
        continue
      files[path] = {'lines': sorted(executable),
                     'missed': sorted(executable - ran), 'branches': {}}
    self.emit('coverage', kind='lines', files=files)

  def _reportCoverage(self, measure: Any) -> None:
    """Writes the coverage coverage.py found: the lines and the branches
    of each file, those never run and never taken."""
    measure.stop()
    handle, path = tempfile.mkstemp(suffix='.json')
    os.close(handle)
    try:
      measure.json_report(outfile=path)
      with open(path, encoding='utf-8') as file:
        report = json.load(file)
    finally:
      os.remove(path)
    files = {}
    for name, entry in report.get('files', {}).items():
      full = os.path.abspath(os.path.join(self.__agent_root__, name))
      lines = sorted(set(entry.get('executed_lines', [])) | set(
          entry.get('missing_lines', [])))
      branches = {}
      for start, end in entry.get('missing_branches', []):
        branches.setdefault(str(start), []).append(end)
      files[full] = {'lines': lines,
                     'missed': sorted(entry.get('missing_lines', [])),
                     'branches': branches}
    self.emit('coverage', kind='branches', files=files)

  def _runPytest(self, pytest: Any, targets: List[str]) -> None:
    """Runs the tests with pytest, telling each outcome."""
    agent = self

    # noinspection PyMethodMayBeStatic
    class Reporter:
      """Tells pytest's collection and outcomes as events; pytest calls
      its hooks on the object."""

      def pytest_collection_finish(self, session: Any) -> None:
        """Tells each test collected."""
        tests = []
        for item in session.items:
          relative, line, name = item.location
          tests.append({'id': item.nodeid, 'file': os.path.join(
              agent.__agent_root__, relative), 'line': (line or 0) + 1,
                        'name': name})
        agent.emit('collected', tests=tests)

      def pytest_runtest_logreport(self, report: Any) -> None:
        """Tells the outcome of a test: of its call, or of its setting up
        or tearing down where those failed."""
        if report.when != 'call' and report.passed:
          return
        if report.when != 'call' and report.skipped and (
            report.when != 'setup'):
          return
        outcome = report.outcome
        if report.when != 'call' and report.failed:
          outcome = 'error'
        relative, line, name = report.location
        message = report.longreprtext if not report.passed else ''
        agent.count(outcome)
        agent.emit('result', id=report.nodeid, file=os.path.join(
            agent.__agent_root__, relative), line=(line or 0) + 1,
                   name=name, outcome=outcome, seconds=report.duration,
                   message=message)

    arguments = list(targets) + ['-p', 'no:cacheprovider',
                                 '--rootdir', self.__agent_root__]
    pytest.main(arguments, plugins=[Reporter()])

  def _findUnittests(self, targets: List[str]) -> Any:
    """Gives the suite of unittest the targets name: whole files, a class
    of one, 'file::Class', or a method, 'file::Class::test'; every file
    of tests where none is named."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    if not targets:
      targets = [self._relative(path) for path in self.findTestFiles()]
    for target in targets:
      parts = target.split('::')
      path = os.path.join(self.__agent_root__, parts[0])
      try:
        module = self.importFile(path)
      except Exception:  # noqa: broadException
        #  Whatever importing the file raised is the outcome of it.
        self.count('error')
        self.emit('result', id=parts[0], file=path, line=1,
                  name=os.path.basename(path), outcome='error', seconds=0,
                  message=traceback.format_exc())
        continue
      if len(parts) == 1:
        suite.addTests(loader.loadTestsFromModule(module))
      else:
        suite.addTests(loader.loadTestsFromName('.'.join(parts[1:]),
                                                module))
    return suite

  def _flatten(self, suite: Any) -> List[Any]:
    """Gives the tests of a suite, its inner suites opened."""
    found = []
    for test in suite:
      if isinstance(test, unittest.TestSuite):
        found += self._flatten(test)
      else:
        found.append(test)
    return found

  def describe(self, test: Any) -> Tuple[str, str, int, str]:
    """Gives the name pytest would give a test of unittest, its file, its
    line and its own name."""
    kind = type(test)
    name = getattr(test, '_testMethodName', str(test))
    module = sys.modules.get(kind.__module__)
    path = getattr(module, '__file__', None) or ''
    if not path:
      return str(test), '', 1, name
    path = os.path.abspath(path)
    line = self.findDefinition(path, kind.__name__, name)
    return ('%s::%s::%s' % (self._relative(path), kind.__name__, name),
            path, line, name)

  def _runUnittest(self, targets: List[str]) -> None:
    """Runs the tests with unittest, telling each outcome."""
    suite = self._findUnittests(targets)
    tests = self._flatten(suite)
    collected = []
    for test in tests:
      if type(test).__name__ in ('_FailedTest', 'ModuleImportFailure'):
        continue
      identity, path, line, name = self.describe(test)
      collected.append({'id': identity, 'file': path, 'line': line,
                        'name': name})
    self.emit('collected', tests=collected)
    agent = self

    class Result(unittest.TestResult):
      """Tells each outcome of unittest as an event."""

      __started_at__ = 0.0
      __failed_parts__ = None
      __outcome_told__ = False

      def __init__(self) -> None:
        """A result of no test yet."""
        super().__init__()
        self.__started_at__ = 0.0
        self.__failed_parts__ = []
        self.__outcome_told__ = False

      def startTest(self, test: Any) -> None:
        """Notes when a test starts."""
        super().startTest(test)
        self.__started_at__ = time.monotonic()
        self.__failed_parts__ = []
        self.__outcome_told__ = False

      def stopTest(self, test: Any) -> None:
        """Tells a test whose parts failed, which unittest tells neither
        a success nor a failure."""
        if not self.__outcome_told__ and self.__failed_parts__:
          self._tell(test, 'failed', '\n'.join(self.__failed_parts__))
        super().stopTest(test)

      def _tell(self, test: Any, outcome: str, message: str = '') -> None:
        """Tells a test's outcome."""
        self.__outcome_told__ = True
        identity, path, line, name = agent.describe(test)
        agent.count(outcome)
        agent.emit('result', id=identity, file=path, line=line, name=name,
                   outcome=outcome, seconds=time.monotonic() - (
                       self.__started_at__), message=message)

      def addSuccess(self, test: Any) -> None:
        """A test passed, unless a part of it failed."""
        super().addSuccess(test)
        if self.__failed_parts__:
          self._tell(test, 'failed', '\n'.join(self.__failed_parts__))
        else:
          self._tell(test, 'passed')

      def addFailure(self, test: Any, error: Any) -> None:
        """A test failed."""
        super().addFailure(test, error)
        self._tell(test, 'failed', self._exc_info_to_string(error, test))

      def addError(self, test: Any, error: Any) -> None:
        """A test raised."""
        super().addError(test, error)
        if hasattr(test, '_testMethodName'):
          self._tell(test, 'error', self._exc_info_to_string(error, test))
        else:
          agent.count('error')
          agent.emit('result', id=str(test), file='', line=1,
                     name=str(test), outcome='error', seconds=0,
                     message=self._exc_info_to_string(error, test))

      def addSkip(self, test: Any, reason: str) -> None:
        """A test skipped."""
        super().addSkip(test, reason)
        self._tell(test, 'skipped', reason)

      def addExpectedFailure(self, test: Any, error: Any) -> None:
        """A test that fails as expected: passed."""
        super().addExpectedFailure(test, error)
        self._tell(test, 'passed')

      def addUnexpectedSuccess(self, test: Any) -> None:
        """A test expected to fail that passed: failed."""
        super().addUnexpectedSuccess(test)
        self._tell(test, 'failed', 'It passed, but was expected to fail.')

      def addSubTest(self, test: Any, subtest: Any, error: Any) -> None:
        """A part of a test: its failure kept for the test's outcome."""
        super().addSubTest(test, subtest, error)
        if error is not None:
          self.__failed_parts__.append('%s\n%s' % (
              subtest, self._exc_info_to_string(error, test)))

    suite.run(Result())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def run(self, targets: List[str], coverage: bool) -> None:
    """Runs the tests the targets name, all where none, measuring what
    they run where asked; see the class."""
    started = time.monotonic()
    os.chdir(self.__agent_root__)
    if self.__agent_root__ not in sys.path:
      sys.path.insert(0, self.__agent_root__)
    measure, kind = None, None
    if coverage:
      try:
        import coverage as measuring
        measure = measuring.Coverage(
            branch=True, data_file=None, source=[self.__agent_root__],
            omit=['*/%s/*' % name for name in self.SKIPPED])
        kind = 'branches'
      except ImportError:
        kind = 'lines'
    try:
      import pytest
    except ImportError:
      pytest = None
    self.emit('start', runner='pytest' if pytest else 'unittest',
              coverage=kind, python='%d.%d.%d' % sys.version_info[:3])
    if measure is not None:
      measure.start()
    elif kind == 'lines':
      self._startTracer()
    try:
      if pytest is not None:
        self._runPytest(pytest, targets)
      else:
        self._runUnittest(targets)
    finally:
      if measure is not None:
        self._reportCoverage(measure)
      elif kind == 'lines':
        self._reportTraced()
      self.emit('done', counts=self.__agent_counts__,
                seconds=time.monotonic() - started)
      self.__agent_events__.close()

  @classmethod
  def main(cls, arguments: List[str]) -> int:
    """Runs the tests as the arguments say: the root, the file of
    events, '--coverage' where asked, then the tests."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path[:] = [item for item in sys.path
                   if os.path.abspath(item or '.') != here]
    root, events = arguments[0], arguments[1]
    rest = arguments[2:]
    coverage = '--coverage' in rest
    targets = [item for item in rest if item != '--coverage']
    cls(root, events).run(targets, coverage)
    return 0


if __name__ == '__main__':
  sys.exit(TestAgent.main(sys.argv[1:]))
