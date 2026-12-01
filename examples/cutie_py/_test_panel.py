"""TestPanel runs the tests of a project in CutiePy and shows what they
told: each test's outcome, what they printed, and what they covered."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import tempfile
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush
from cutienator.QtWidgets import QAbstractItemView, QHBoxLayout, QLabel
from cutienator.QtWidgets import QSplitter, QTableWidget, QTableWidgetItem
from cutienator.QtWidgets import QTabWidget, QTreeWidget, QTreeWidgetItem
from cutienator.QtWidgets import QVBoxLayout, QWidget

from ..cute_kit import Button, Theme
from ._output_view import OutputView
from ._script_runner import ScriptRunner
from ._test_results import TestResults

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  RunAction = Callable[[List[str], bool], None]
  OpenAction = Callable[[str, int], None]
  ResultsAction = Callable[[TestResults], None]


class TestPanel(QWidget):
  """
  The panel Tests: Run All, Run Failed, Run Selected, Run All With
  Coverage and Stop at the top, with what the last run told; under them
  three tabs:

  - Results: the tests by file and class, each with its outcome, as a
    mark and a color, and its time, its id in its tooltip; the message
    of the one chosen under them, its lines of a traceback links to the
    file and line; a double click opens a test where it is written.
  - Output: what the run printed.
  - Coverage: each file the run covered, its lines run of those that
    can run, and the branches never taken, its path in its tooltip; a
    double click opens the file at its first line never run.

  The buttons ask the function 'setRunAction' sets to run the tests
  named, all where none, with or without coverage; it calls 'start'
  with the Python and the environment of the project. 'start' runs
  'TestAgent' in that Python, and the panel reads its events as they
  come, giving the results to the function 'setResultsAction' sets each
  time they change, and once more at the end.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  AGENT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       '_test_agent.py')
  #  How each outcome is drawn: its mark and the color of the theme.
  LOOKS = {'passed': ('✓', 'green'), 'failed': ('✗', 'red'),
           'error': ('!', 'orange'), 'skipped': ('○', 'muted'),
           None: ('…', 'muted')}
  TICK = 150

  #  Fallback Variables

  #  Private Variables
  __test_runner__ = None
  __test_results__ = None
  __events_path__ = None
  __test_root__ = None
  __test_tree__ = None
  __test_details__ = None
  __test_output__ = None
  __coverage_table__ = None
  __test_tabs__ = None
  __test_summary__ = None
  __run_action__ = None
  __open_action__ = None
  __results_action__ = None
  __timer_id__ = None
  __test_items__ = None
  #  Python keeps the buttons, or Qt's calls of their functions would
  #  find them gone.
  __panel_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getResults(self) -> Optional[TestResults]:
    """Gives the results of the last run, or None before one."""
    return self.__test_results__

  def getTree(self) -> QTreeWidget:
    """Gives the tree of the tests."""
    return self.__test_tree__

  def getDetails(self) -> OutputView:
    """Gives the view of the message of the test chosen."""
    return self.__test_details__

  def getOutput(self) -> OutputView:
    """Gives the view of what the run printed."""
    return self.__test_output__

  def getCoverageTable(self) -> QTableWidget:
    """Gives the table of the coverage."""
    return self.__coverage_table__

  def getTabs(self) -> QTabWidget:
    """Gives the tabs of the panel."""
    return self.__test_tabs__

  def getSummary(self) -> str:
    """Gives what the line at the top says."""
    return self.__test_summary__.text()

  def getButton(self, name: str) -> Button:
    """Gives a button by its name: 'all', 'failed', 'selected',
    'coverage' or 'stop'."""
    return self.__panel_buttons__[name]

  def isRunning(self) -> bool:
    """Tells whether a run is going."""
    return self.__test_runner__.isRunning()

  def findSelectedIds(self) -> List[str]:
    """Gives the ids of the tests, classes or files chosen in the
    tree."""
    return [item.toolTip(0) for item in self.__test_tree__.selectedItems()
            if item.toolTip(0)]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRunAction(self, action: RunAction) -> None:
    """Sets the function asked to run tests: the ids, all where none,
    and whether to measure coverage."""
    self.__run_action__ = action

  def setOpenAction(self, action: OpenAction) -> None:
    """Sets the function that opens a file at a line."""
    self.__open_action__ = action
    self.__test_details__.setOpenAction(action)
    self.__test_output__.setOpenAction(action)

  def setResultsAction(self, action: ResultsAction) -> None:
    """Sets the function given the results each time they change."""
    self.__results_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The panel, before any run."""
    super().__init__(parent)
    runner = ScriptRunner(self)
    runner.setOutputAction(lambda text, kind: self.__test_output__.append(
        text, kind))
    runner.setFinishAction(self._finish)
    buttons = {}
    for key, text, action in (
        ('all', 'Run All', lambda: self._ask([], False)),
        ('failed', 'Run Failed', self.runFailed),
        ('selected', 'Run Selected', lambda: self._ask(
            self.findSelectedIds(), False)),
        ('coverage', 'Run All With Coverage', lambda: self._ask([], True)),
        ('stop', 'Stop', self.stop)):
      button = Button(text)
      button.setAction(action)
      buttons[key] = button
    summary = QLabel('No run yet.')
    summary.setWordWrap(True)
    top = QHBoxLayout()
    for key in ('all', 'failed', 'selected', 'coverage', 'stop'):
      top.addWidget(buttons[key])
    top.addWidget(summary, 1)
    tree = QTreeWidget()
    tree.setColumnCount(2)
    tree.setHeaderLabels(['Test', 'Time'])
    tree.setSelectionMode(
        QAbstractItemView.SelectionMode.ExtendedSelection)
    tree.currentItemChanged.connect(lambda current, _: self._showDetails(
        current))
    tree.itemDoubleClicked.connect(lambda item, _: self._openItem(item))
    details = OutputView()
    split = QSplitter(Qt.Orientation.Vertical)
    split.addWidget(tree)
    split.addWidget(details)
    output = OutputView()
    table = QTableWidget(0, 4)
    table.setHorizontalHeaderLabels(['File', 'Lines run', 'Of lines',
                                     'Branches never taken'])
    table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    table.setSelectionBehavior(
        QAbstractItemView.SelectionBehavior.SelectRows)
    table.verticalHeader().setVisible(False)
    table.horizontalHeader().setStretchLastSection(True)
    table.cellDoubleClicked.connect(lambda row, _: self._openCovered(row))
    tabs = QTabWidget()
    tabs.addTab(split, 'Results')
    tabs.addTab(output, 'Output')
    tabs.addTab(table, 'Coverage')
    layout = QVBoxLayout(self)
    layout.setContentsMargins(4, 4, 4, 4)
    layout.addLayout(top)
    layout.addWidget(tabs, 1)
    self.__test_runner__, self.__panel_buttons__ = runner, buttons
    self.__test_tree__, self.__test_details__ = tree, details
    self.__test_output__, self.__coverage_table__ = output, table
    self.__test_tabs__, self.__test_summary__ = tabs, summary
    self.__test_items__ = {}
    self._showButtons()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _ask(self, ids: List[str], coverage: bool) -> None:
    """Asks for a run of the tests named, all where none."""
    if self.__run_action__ is not None:
      self.__run_action__(list(ids), coverage)

  def _showButtons(self) -> None:
    """Enables the buttons that can do anything now."""
    running = self.isRunning()
    results = self.__test_results__
    failed = bool(results and results.getFailedIds())
    buttons = self.__panel_buttons__
    for key in ('all', 'selected', 'coverage'):
      buttons[key].setEnabled(not running)
    buttons['failed'].setEnabled(not running and failed)
    buttons['stop'].setEnabled(running)

  def _poll(self) -> None:
    """Reads the events that came, and shows them where any did."""
    results, path = self.__test_results__, self.__events_path__
    if results is None or path is None:
      return
    if results.readEvents(path):
      self.refresh()
      if self.__results_action__ is not None:
        self.__results_action__(results)

  def _finish(self, code: int, crashed: bool, seconds: float) -> None:
    """Ends a run: the last events read, the file of events taken away,
    and what the run told shown."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    self._poll()
    path, self.__events_path__ = self.__events_path__, None
    if path is not None and os.path.isfile(path):
      os.remove(path)
    results = self.__test_results__
    if crashed or (results is not None and not results.isDone()):
      self.__test_output__.append(
          '\nThe run ended before the tests told their end (code %d).\n'
          % code, 'error')
      self.__test_tabs__.setCurrentIndex(1)
    self.refresh()
    if self.__results_action__ is not None and results is not None:
      self.__results_action__(results)

  def _place(self, record: Dict[str, object]) -> QTreeWidgetItem:
    """Gives the row of a test, made under the rows of its file and
    class where it is new."""
    identity = str(record['id'])
    items = self.__test_items__
    if identity in items:
      return items[identity]
    parts = identity.split('::')
    parent = None
    for depth in range(1, len(parts)):
      key = '::'.join(parts[:depth])
      if key not in items:
        item = QTreeWidgetItem([parts[depth - 1], ''])
        item.setToolTip(0, key)
        if parent is None:
          self.__test_tree__.addTopLevelItem(item)
        else:
          parent.addChild(item)
        item.setExpanded(True)
        items[key] = item
      parent = items[key]
    item = QTreeWidgetItem([parts[-1], ''])
    item.setToolTip(0, identity)
    if parent is None:
      self.__test_tree__.addTopLevelItem(item)
    else:
      parent.addChild(item)
    items[identity] = item
    return item

  def _showDetails(self, item: Optional[QTreeWidgetItem]) -> None:
    """Shows the message of the test of a row."""
    details = self.__test_details__
    details.clear()
    results = self.__test_results__
    if item is None or results is None:
      return
    record = results.getTest(item.toolTip(0))
    if record is None:
      return
    outcome = record['outcome'] or 'not run yet'
    details.append('%s: %s\n' % (record['id'], outcome), 'system')
    if record['message']:
      details.append(record['message'], 'error' if outcome in (
          'failed', 'error') else 'output')

  def _openItem(self, item: QTreeWidgetItem) -> None:
    """Opens the test of a row where it is written."""
    results = self.__test_results__
    if results is None or self.__open_action__ is None:
      return
    record = results.getTest(item.toolTip(0))
    if record is not None and record['file']:
      self.__open_action__(record['file'], record['line'])

  def _openCovered(self, row: int) -> None:
    """Opens the file of a row of the coverage at its first line never
    run, or its first line."""
    results = self.__test_results__
    item = self.__coverage_table__.item(row, 0)
    if results is None or item is None or self.__open_action__ is None:
      return
    path = item.toolTip()
    entry = results.getCoverage(path) or {}
    missed = sorted(entry.get('missed', ())) or sorted(
        entry.get('branches', {})) or [1]
    self.__open_action__(path, missed[0])

  def _showCoverage(self) -> None:
    """Fills the table of the coverage from the results."""
    results = self.__test_results__
    table = self.__coverage_table__
    files = results.getCoverageFiles() if results is not None else []
    table.setRowCount(len(files))
    root = self.__test_root__ or ''
    for row, path in enumerate(files):
      total, ran, branches = results.summarize(path)
      share = 100.0 * ran / total if total else 100.0
      shown = os.path.relpath(path, root) if root else path
      cells = (shown, '%d (%.0f %%)' % (ran, share), str(total),
               str(branches) if results.getCoverageKind() == 'branches'
               else 'not measured')
      for column, text in enumerate(cells):
        item = QTableWidgetItem(text)
        if column == 0:
          item.setToolTip(path)
        if column == 1:
          item.setForeground(QBrush(Theme.getColor(
              'green' if ran == total else 'orange' if share >= 80
              else 'red')))
        table.setItem(row, column, item)
    table.resizeColumnsToContents()

  def _describe(self) -> str:
    """Says what the last run told, for the line at the top."""
    results = self.__test_results__
    if results is None:
      return 'No run yet.'
    counts = results.getCounts()
    words = ['%d %s' % (counts[key], key) for key in (
        'passed', 'failed', 'error', 'skipped', 'pending') if counts[key]]
    said = ', '.join(words) or 'No tests found'
    if results.getRunner():
      said += ', by %s' % results.getRunner()
    if results.isDone() and results.getSeconds() is not None:
      said += ', in %.1f s' % results.getSeconds()
    elif self.isRunning():
      said += '; running...'
    if results.hasCoverage():
      total = ran = branches = 0
      for path in results.getCoverageFiles():
        each = results.summarize(path)
        total, ran, branches = (total + each[0], ran + each[1],
                                branches + each[2])
      said += '. Coverage: %.0f %% of lines' % (
          100.0 * ran / total if total else 100.0)
      if results.getCoverageKind() == 'branches':
        said += ', %d branches never taken' % branches
      else:
        said += '; branches need coverage.py in the environment'
    return said + '.'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: object) -> None:
    """Reads the events that came while a run goes."""
    self._poll()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, python: str, root: str, ids: List[str], coverage: bool,
            environment: Dict[str, str]) -> None:
    """
    Runs the tests the ids name, all where none, with a Python in the
    root of a project, with an environment, measuring coverage where
    asked; a run going is stopped first.

    Raises
    ------

    OSError
      The Python did not start.
    """
    if self.isRunning():
      self.stop()
    handle, path = tempfile.mkstemp(prefix='cutiepy_tests_',
                                    suffix='.jsonl')
    os.close(handle)
    self.__events_path__, self.__test_root__ = path, root
    self.__test_results__ = TestResults()
    self.__test_items__ = {}
    self.__test_tree__.clear()
    self.__test_details__.clear()
    self.__test_output__.clear()
    self.__coverage_table__.setRowCount(0)
    arguments = [self.AGENT, root, path] + (
        ['--coverage'] if coverage else []) + list(ids)
    try:
      self.__test_runner__.start(python, arguments, root, environment)
    except OSError:
      os.remove(path)
      self.__events_path__ = None
      raise
    self.__timer_id__ = self.startTimer(self.TICK)
    self.__test_tabs__.setCurrentIndex(0)
    self.refresh()

  def runFailed(self) -> None:
    """Asks for a run of the tests that failed or raised last time."""
    results = self.__test_results__
    if results is not None and results.getFailedIds():
      self._ask(results.getFailedIds(), False)

  def stop(self) -> None:
    """Stops the run going."""
    self.__test_runner__.stop()

  def refresh(self) -> None:
    """Shows what the results tell: each test's row, the summary, the
    coverage, and the buttons that can do anything."""
    results = self.__test_results__
    if results is not None:
      for record in results.getTests():
        item = self._place(record)
        mark, color = self.LOOKS.get(record['outcome'], self.LOOKS[None])
        item.setText(0, '%s %s' % (mark, str(record['id']).split(
            '::')[-1]))
        item.setForeground(0, QBrush(Theme.getColor(color)))
        seconds = record['seconds']
        item.setText(1, '' if seconds is None else '%.3f s' % seconds)
      self.__test_tree__.resizeColumnToContents(0)
      if results.hasCoverage():
        self._showCoverage()
    self.__test_summary__.setText(self._describe())
    self._showButtons()
