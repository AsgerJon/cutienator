"""TestResults is what one run of the tests of a project told: each test's
outcome and what the run covered, read from the events of 'TestAgent'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Record = Dict[str, Any]
  Coverage = Dict[str, Any]


class TestResults:
  """
  One run of tests, as the events of 'TestAgent' tell it, read as they
  come by 'readEvents' from the file the agent writes, a line of JSON
  each: the runner and the kind of coverage; each test collected, with
  its file, line and name, its outcome once known, 'passed', 'failed',
  'error' or 'skipped', its time and its message; and at the end, where
  coverage was asked, each file's lines that can run, those that did
  not, and the branches never taken.

  Each test is a dict: 'id', the name pytest gives it,
  'tests/test_x.py::TestX::test_y'; 'file', its full path; 'line', from
  1; 'name'; 'outcome', None until run; 'seconds'; 'message'.

  'findCoverageMarks' gives the mark of each line of a file for the
  gutter: 'covered', 'missed', or 'partial' where a branch of it was
  never taken; 'describeLine' says which.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _normal(path: str) -> str:
    """Gives a path as the results key files by."""
    return os.path.normcase(os.path.abspath(path))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  OUTCOMES = ('passed', 'failed', 'error', 'skipped')

  #  Fallback Variables

  #  Private Variables
  __test_records__ = None
  __test_order__ = None
  __coverage_files__ = None
  __coverage_kind__ = None
  __test_runner__ = None
  __run_done__ = False
  __run_seconds__ = None
  __events_read__ = 0
  __events_rest__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTests(self) -> List[Record]:
    """Gives every test, in the order they were told."""
    return [dict(self.__test_records__[key]) for key in self.__test_order__]

  def getTest(self, identity: str) -> Optional[Record]:
    """Gives a test by its id, or None."""
    record = self.__test_records__.get(identity)
    return None if record is None else dict(record)

  def getFailedIds(self) -> List[str]:
    """Gives the ids of the tests that failed or raised."""
    return [key for key in self.__test_order__
            if self.__test_records__[key]['outcome'] in ('failed',
                                                         'error')]

  def getCounts(self) -> Dict[str, int]:
    """Gives how many tests had each outcome, and 'pending' those not
    yet run."""
    counts = dict.fromkeys(self.OUTCOMES + ('pending',), 0)
    for record in self.__test_records__.values():
      counts[record['outcome'] or 'pending'] += 1
    return counts

  def getRunner(self) -> Optional[str]:
    """Gives 'pytest' or 'unittest', once the run told it."""
    return self.__test_runner__

  def getCoverageKind(self) -> Optional[str]:
    """Gives what the coverage measured: 'branches', by coverage.py,
    'lines', by the agent's own tracer, or None where none was asked."""
    return self.__coverage_kind__

  def isDone(self) -> bool:
    """Tells whether the run told its end."""
    return self.__run_done__

  def getSeconds(self) -> Optional[float]:
    """Gives how long the run took, once done."""
    return self.__run_seconds__

  def hasCoverage(self) -> bool:
    """Tells whether the run told its coverage."""
    return bool(self.__coverage_files__)

  def getCoverageFiles(self) -> List[str]:
    """Gives the files the coverage tells of, by path."""
    return sorted(entry['path'] for entry in (
        self.__coverage_files__ or {}).values())

  def getCoverage(self, path: str) -> Optional[Coverage]:
    """Gives the coverage of a file: 'lines', those that can run,
    'missed', those that did not, and 'branches', by line, the lines
    each never went to (a line below 1 is leaving the function); None
    where the run tells nothing of it."""
    return (self.__coverage_files__ or {}).get(self._normal(path))

  def getOutcomesOfFile(self, path: str) -> Dict[int, str]:
    """Gives the outcome of each test of a file that ran, by its line."""
    wanted = self._normal(path)
    found = {}
    for record in self.__test_records__.values():
      if record['outcome'] and record['file'] and self._normal(
          record['file']) == wanted:
        found[record['line']] = record['outcome']
    return found

  def getOutcomesById(self) -> Dict[str, str]:
    """Gives the outcome of each test that ran, by its id."""
    return {key: record['outcome']
            for key, record in self.__test_records__.items()
            if record['outcome']}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """Results of a run not yet begun."""
    self.__test_records__ = {}
    self.__test_order__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _keep(self, entry: Record) -> Record:
    """Gives the record of a test, made where it is new."""
    identity = entry['id']
    record = self.__test_records__.get(identity)
    if record is None:
      record = {'id': identity, 'file': entry.get('file', ''),
                'line': entry.get('line', 1), 'name': entry.get(
                    'name', identity), 'outcome': None, 'seconds': None,
                'message': ''}
      self.__test_records__[identity] = record
      self.__test_order__.append(identity)
    return record

  def apply(self, event: Record) -> None:
    """Takes in one event of the agent; one of no kind it knows is left
    alone, so that an agent of a later CutiePy does no harm."""
    kind = event.get('event')
    if kind == 'start':
      self.__test_runner__ = event.get('runner')
      self.__coverage_kind__ = event.get('coverage')
    elif kind == 'collected':
      for entry in event.get('tests', []):
        self._keep(entry)
    elif kind == 'result':
      record = self._keep(event)
      if event.get('file'):
        record['file'], record['line'] = event['file'], event.get(
            'line', record['line'])
      record['outcome'] = event.get('outcome')
      record['seconds'] = event.get('seconds')
      record['message'] = event.get('message') or ''
    elif kind == 'coverage':
      files = {}
      for path, entry in event.get('files', {}).items():
        files[self._normal(path)] = {
            'path': path, 'lines': set(entry.get('lines', [])),
            'missed': set(entry.get('missed', [])),
            'branches': {int(line): list(ends) for line, ends in entry.get(
                'branches', {}).items()}}
      self.__coverage_files__ = files
    elif kind == 'done':
      self.__run_done__ = True
      self.__run_seconds__ = event.get('seconds')

  def readEvents(self, path: str) -> bool:
    """Reads the events written to a file since the last read, a line
    being written left for the next; tells whether any came."""
    try:
      with open(path, encoding='utf-8') as file:
        file.seek(self.__events_read__)
        text = file.read()
        self.__events_read__ = file.tell()
    except OSError:
      return False
    text = self.__events_rest__ + text
    lines = text.split('\n')
    self.__events_rest__ = lines.pop()
    came = False
    for line in lines:
      if not line.strip():
        continue
      try:
        event = json.loads(line)
      except ValueError:
        continue
      self.apply(event)
      came = True
    return came

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findCoverageMarks(self, path: str) -> Dict[int, str]:
    """Gives the mark of each line of a file that can run: 'covered',
    'missed', or 'partial' where it ran and a branch of it was never
    taken; none where the run tells nothing of the file."""
    entry = self.getCoverage(path)
    if entry is None:
      return {}
    marks = {}
    for line in entry['lines']:
      if line in entry['missed']:
        marks[line] = 'missed'
      elif line in entry['branches']:
        marks[line] = 'partial'
      else:
        marks[line] = 'covered'
    return marks

  def describeLine(self, path: str, line: int) -> str:
    """Says how the run covered a line of a file, for its tooltip."""
    entry = self.getCoverage(path)
    if entry is None or line not in entry['lines']:
      return ''
    if line in entry['missed']:
      return 'Never run by the tests.'
    ends = entry['branches'].get(line)
    if not ends:
      return 'Run by the tests.'
    words = ['line %d' % end if end > 0 else 'leaving the function'
             for end in sorted(ends, key=lambda end: (end < 1, end))]
    return 'Run, but never went on to %s.' % ', '.join(words)

  def summarize(self, path: str) -> Tuple[int, int, int]:
    """Gives the lines of a file that can run, those of them that ran,
    and the branches never taken."""
    entry = self.getCoverage(path)
    if entry is None:
      return 0, 0, 0
    total = len(entry['lines'])
    return (total, total - len(entry['missed']), sum(
        len(ends) for ends in entry['branches'].values()))
