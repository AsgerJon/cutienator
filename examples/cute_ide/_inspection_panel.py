"""InspectionPanel is Inspect Code of Cute IDE: every inspection of the
profile in use made over a file, a folder or the whole project, and
the problems found in a tree."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING

from cutienator.QtCore import QSize
from cutienator.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ..cute_kit import Button, Row, RowList
from ._code_analysis import CodeAnalysis
from ._inspections import Inspections
from ._problem import Problem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Tuple

  from cutienator.QtCore import QTimerEvent

  from ._ide_settings import IdeSettings

  Opener = Callable[[str, int, int, int], None]
  Found = Tuple[str, Problem]


class InspectionPanel(QWidget):
  """
  Inspect Code, as PyCharm's: the files of a scope analysed a little at
  a time on a timer of the panel, so the window stays quick through a
  large project, with the settings the window gives at the start, its
  profile of inspections among them. The problems found show as they
  come, in a tree: the group of the inspection, the inspection, the
  file, and each problem with its line; code Python refuses comes
  first, as 'Python refuses'. A double click or Return on a problem
  opens its file at it, where Alt+Enter offers its fixes; on any other
  row it folds the row's rows away, or shows them again. Expand All and
  Collapse All do so for all; Rerun inspects the same files again.

  A file open in an editor is inspected as typed, as PyCharm does, the
  others as saved. A file that cannot be read, as one not in UTF-8, is
  counted and named under 'Not read'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  How long a tick of the timer analyses, in seconds.
  TICK = 0.03
  REFUSED = 'Python refuses'
  UNREAD = 'Not read'
  BADGES = {
      Problem.ERROR: ('E', 'red'),
      Problem.WARNING: ('W', 'yellow'),
      Problem.WEAK: ('i', 'muted'),
      Problem.INFO: ('-', 'muted'),
  }

  #  Fallback Variables

  #  Private Variables
  __relative_source__ = None
  __open_action__ = None
  __settings_source__ = None
  __text_source__ = None
  __panel_status__ = None
  __panel_results__ = None
  __panel_buttons__ = None
  #  The files of the scope, its name, those left, the settings of the
  #  run, the problems found by inspection, the files not read, how
  #  many were done, and the rows folded away, by what they show.
  __scope_files__ = None
  __scope_title__ = ''
  __files_left__ = None
  __run_settings__ = None
  __found_problems__ = None
  __files_unread__ = None
  __files_done__ = 0
  __folded_rows__ = None
  __timer_id__ = None
  __shown_count__ = -1

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getResults(self) -> RowList:
    """Gives the tree of the problems found, as rows."""
    return self.__panel_results__

  def getStatus(self) -> QLabel:
    """Gives the line telling how the inspection goes."""
    return self.__panel_status__

  def getFound(self) -> Dict[Optional[str], List[Found]]:
    """Gives the problems found so far by the key of their inspection,
    None for code Python refuses, each with its file."""
    return {key: list(found)
            for key, found in (self.__found_problems__ or {}).items()}

  def isInspecting(self) -> bool:
    """Tells whether files are left to inspect."""
    return bool(self.__files_left__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setRelativeSource(self, source: Callable[[str], str]) -> None:
    """Sets the function that gives a path from the folder open."""
    self.__relative_source__ = source

  def setOpenAction(self, action: Opener) -> None:
    """Sets the function that opens a file at a line, column and
    length."""
    self.__open_action__ = action

  def setTextSource(self, source: Callable[[str], Optional[str]]) -> None:
    """Sets the function that gives the text of a file as an editor
    holds it, or None for a file to read from the disk."""
    self.__text_source__ = source

  def setSettingsSource(self, source: Callable[[], IdeSettings]) -> None:
    """Sets the function that gives the settings an inspection runs
    with."""
    self.__settings_source__ = source

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The panel, with nothing inspected yet."""
    super().__init__(parent)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(6, 6, 6, 6)
    rows.setSpacing(4)
    top = QHBoxLayout()
    status = QLabel('Code > Inspect Code... chooses what to inspect.')
    buttons = {text: Button(text) for text in (
        'Rerun', 'Stop', 'Expand All', 'Collapse All')}
    buttons['Rerun'].setAction(self.rerun)
    buttons['Stop'].setAction(self.stop)
    buttons['Expand All'].setAction(lambda: self._foldAll(False))
    buttons['Collapse All'].setAction(lambda: self._foldAll(True))
    top.addWidget(status, 1)
    for button in buttons.values():
      top.addWidget(button)
    results = RowList()
    results.setEmptyText('No problems found.')
    results.setChooseAction(self._choose)
    rows.addLayout(top)
    rows.addWidget(results, 1)
    self.__panel_status__, self.__panel_results__ = status, results
    self.__panel_buttons__ = buttons
    self.__folded_rows__ = set()
    self.__found_problems__ = {}
    self.__files_unread__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _relative(self, path: str) -> str:
    """Gives a path from the folder open."""
    if self.__relative_source__ is None:
      return path
    return self.__relative_source__(path)

  def _stopTimer(self) -> None:
    """Stops the timer of the inspection."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None

  def _inspect(self, path: str) -> None:
    """Analyses one file, as an editor holds it where one does, and
    keeps its problems."""
    text = None
    if self.__text_source__ is not None:
      text = self.__text_source__(path)
    if text is None:
      try:
        with open(path, encoding='utf-8') as file:
          text = file.read()
      except (OSError, UnicodeDecodeError):
        self.__files_unread__.append(path)
        return
    analysis = CodeAnalysis.analyze(text, path, self.__run_settings__)
    for problem in analysis.getProblems():
      self.__found_problems__.setdefault(problem.getKey(), []).append(
          (path, problem))

  def _findRows(self) -> List[Row]:
    """Gives the rows of the tree, the rows under a folded one left
    out."""
    folded, rows = self.__folded_rows__, []
    found = self.__found_problems__

    def addFiles(found: List[Found], indent: int, under: tuple) -> None:
      """Adds a row of each file and, unless folded, of its problems."""
      byFile = {}
      for path, problem in found:
        byFile.setdefault(path, []).append(problem)
      for path in sorted(byFile, key=self._relative):
        problems = byFile[path]
        mark = under + (path,)
        rows.append(Row(self._relative(path), '%d' % len(problems),
                        ('F', 'cyan'), ('fold', mark), indent))
        if mark in folded:
          continue
        for problem in problems:
          rows.append(Row(problem.getMessage(), 'line %d' % (
              problem.getLine()), self.BADGES[problem.getSeverity()],
              ('problem', path, problem), indent + 1))

    if None in found:
      mark = (self.REFUSED,)
      rows.append(Row(self.REFUSED, '%d' % len(found[None]),
                      ('E', 'red'), ('fold', mark), 0, True))
      if mark not in folded:
        addFiles(found[None], 1, mark)
    for group in Inspections.GROUPS:
      keys = [entry[0] for entry in Inspections.getEntries(group)
              if entry[0] in found]
      if not keys:
        continue
      mark = (group,)
      rows.append(Row(group, '%d' % sum(len(found[key]) for key in keys),
                      None, ('fold', mark), 0, True))
      if mark in folded:
        continue
      for key in keys:
        entry = Inspections.getEntry(key)
        shown = entry[2] if group == 'Python' else '%s  %s' % (
            key, entry[2])
        inner = mark + (key,)
        rows.append(Row(shown, '%d' % len(found[key]), None,
                        ('fold', inner), 1, True))
        if inner not in folded:
          addFiles(found[key], 2, inner)
    if self.__files_unread__:
      mark = (self.UNREAD,)
      rows.append(Row(self.UNREAD, '%d' % len(self.__files_unread__),
                      ('?', 'orange'), ('fold', mark), 0, True))
      if mark not in folded:
        for path in self.__files_unread__:
          rows.append(Row(self._relative(path), 'not UTF-8 or not there',
                          None, ('unread', path), 1))
    return rows

  def _show(self) -> None:
    """Shows the tree as it is and how far the inspection is."""
    self.__panel_results__.setRows(self._findRows(), keep=True)
    count = sum(len(found) for found in self.__found_problems__.values())
    total = len(self.__scope_files__ or ())
    text = '%s: %d problem%s in %d of %d file%s' % (
        self.__scope_title__, count, '' if count == 1 else 's',
        self.__files_done__, total, '' if total == 1 else 's')
    if self.isInspecting():
      text += ', inspecting...'
    self.__panel_status__.setText(text)

  def _choose(self, row: Row) -> None:
    """Opens a problem at its place, or folds a row, or shows its rows
    again."""
    payload = row.getPayload()
    if payload[0] == 'problem':
      _, path, problem = payload
      if self.__open_action__ is not None:
        self.__open_action__(path, problem.getLine(), problem.getColumn(),
                             problem.getLength())
      return
    if payload[0] == 'fold':
      mark = payload[1]
      if mark in self.__folded_rows__:
        self.__folded_rows__.discard(mark)
      else:
        self.__folded_rows__.add(mark)
      self._show()

  def _foldAll(self, fold: bool) -> None:
    """Folds every row that has rows, or shows them all."""
    self.__folded_rows__ = set()
    if fold:
      self.__folded_rows__ = {
          row.getPayload()[1] for row in self._findRows()
          if row.getPayload()[0] == 'fold' and row.getIndent() == 0}
    self._show()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """As high as the panels at the bottom."""
    return QSize(600, 220)

  def timerEvent(self, event: QTimerEvent) -> None:
    """Inspects files for a while, and shows what is found."""
    end = time.monotonic() + self.TICK
    while self.__files_left__ and time.monotonic() < end:
      self._inspect(self.__files_left__.pop(0))
      self.__files_done__ += 1
    self._show()
    if not self.__files_left__:
      self._stopTimer()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def start(self, title: str, files: List[str]) -> None:
    """
    Begins to inspect the files of Python of a scope, named by a title,
    as 'Whole Project', with the settings the window gives now.

    Raises
    ------

    RuntimeError
      The panel has no source of settings.
    """
    if self.__settings_source__ is None:
      raise RuntimeError('The panel of Inspect Code has no settings.')
    self._stopTimer()
    self.__scope_title__ = title
    self.__scope_files__ = sorted(
        path for path in files if path.endswith('.py'))
    self.__files_left__ = list(self.__scope_files__)
    self.__run_settings__ = self.__settings_source__()
    self.__found_problems__ = {}
    self.__files_unread__ = []
    self.__files_done__ = 0
    self.__folded_rows__ = set()
    self.__panel_results__.setRows([])
    self._show()
    self.__timer_id__ = self.startTimer(0)

  def rerun(self) -> None:
    """Inspects the same files again, with the settings of now."""
    if self.__scope_files__ is None:
      return
    self.start(self.__scope_title__, list(self.__scope_files__))

  def stop(self) -> None:
    """Stops the inspection where it is."""
    self._stopTimer()
    self.__files_left__ = []
    self._show()

  def finish(self) -> None:
    """Inspects every file left at once, as a check would."""
    while self.__files_left__:
      self._inspect(self.__files_left__.pop(0))
      self.__files_done__ += 1
    self._stopTimer()
    self._show()

  @staticmethod
  def findFolderFiles(files: List[str], folder: str) -> List[str]:
    """Gives the files of a list inside a folder."""
    inside = os.path.join(os.path.abspath(folder), '')
    return [path for path in files
            if os.path.abspath(path).startswith(inside)]
