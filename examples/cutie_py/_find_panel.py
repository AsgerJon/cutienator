"""FindPanel is Find in Files of CutiePy: a search through the files of
the folder open."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import fnmatch
import os
import re
from typing import TYPE_CHECKING

from cutienator.QtCore import QSize, Qt
from cutienator.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ..cute_kit import Button, CheckBox, Row, RowList, SearchField
from ._file_search import FileSearch
from ._name_search import NameSearch
from ._text_search import TextSearch

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional

  from cutienator.QtCore import QTimerEvent

  Opener = Callable[[str, int, int, int], None]
  Replacer = Callable[[TextSearch, str, List[str]], None]


class FindPanel(QWidget):
  """
  Find in Files: a field of what to find, the boxes Match Case, Words
  and Regex, a field of the kinds of files, as '*.py, *.txt', and the
  places found, a row for each file and a row for each place under it,
  the letters found bold. A double click or Return opens the file at
  the place.

  In the mode of Replace in Files, a field of what to put in place of
  each place found shows too, and 'Replace All' gives the search, the
  replacement and the files found in to the action of
  'setReplaceAction', which does it; see 'FileReplacer'.

  The search runs a little at a time on a timer of the panel, through
  'FileSearch', so the window stays quick through a large folder, and
  the places show as they are found.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __files_source__ = None
  __relative_source__ = None
  __open_action__ = None
  __query_field__ = None
  __mask_field__ = None
  __panel_boxes__ = None
  __status_label__ = None
  __panel_results__ = None
  __panel_button__ = None
  __panel_search__ = None
  __shown_count__ = -1
  __timer_id__ = None
  __replace_field__ = None
  __replace_button__ = None
  __replace_action__ = None
  __panel_query__ = None
  __texts_source__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getResults(self) -> RowList:
    """Gives the list of places found."""
    return self.__panel_results__

  def getQueryField(self) -> SearchField:
    """Gives the field of what to find."""
    return self.__query_field__

  def getReplaceField(self) -> SearchField:
    """Gives the field of what to put in place of each place found."""
    return self.__replace_field__

  def isReplacing(self) -> bool:
    """Tells whether the panel is in the mode of Replace in Files."""
    return self.__replace_field__.isVisibleTo(self)

  def getFoundPaths(self) -> List[str]:
    """Gives the files the search found in, in order."""
    if self.__panel_search__ is None:
      return []
    paths: List[str] = []
    for hit in self.__panel_search__.getHits():
      if hit.getPath() not in paths:
        paths.append(hit.getPath())
    return paths

  def isSearching(self) -> bool:
    """Tells whether a search is running."""
    return self.__timer_id__ is not None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFilesSource(self, source: Callable[[], List[str]]) -> None:
    """Sets the function that gives the paths of the files to search."""
    self.__files_source__ = source

  def setTextsSource(self, source: Callable[[], Dict[str, str]]) -> None:
    """Sets the function that gives the texts of the files open, by
    path, searched in place of the files on the disk."""
    self.__texts_source__ = source

  def setRelativeSource(self, source: Callable[[str], str]) -> None:
    """Sets the function that gives a path from the folder open."""
    self.__relative_source__ = source

  def setReplaceAction(self, action: Replacer) -> None:
    """Sets the function given the search, the replacement and the
    files found in, by Replace All."""
    self.__replace_action__ = action

  def setReplaceMode(self, replacing: bool) -> None:
    """Shows or hides the field of the replacement and Replace All."""
    self.__replace_field__.setVisible(replacing)
    self.__replace_button__.setVisible(replacing)

  def setOpenAction(self, action: Opener) -> None:
    """Sets the function given the path, line, column and length of a
    place chosen."""
    self.__open_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The panel, with nothing found yet."""
    super().__init__(parent)
    rows = QVBoxLayout(self)
    rows.setContentsMargins(6, 6, 6, 6)
    rows.setSpacing(4)
    top = QHBoxLayout()
    query, mask = SearchField(), SearchField()
    query.setPlaceholderText('Find in files')
    mask.setPlaceholderText('Files, as *.py')
    mask.setMaximumWidth(160)
    for field in (query, mask):
      field.setKeyAction(Qt.Key.Key_Return, self.start)
      field.setKeyAction(Qt.Key.Key_Enter, self.start)
    boxes = [CheckBox(text) for text in ('Match Case', 'Words', 'Regex')]
    button = Button('Find')
    button.setAction(self.start)
    top.addWidget(query, 1)
    for box in boxes:
      box.setFocusPolicy(Qt.FocusPolicy.NoFocus)
      top.addWidget(box)
    top.addWidget(mask)
    top.addWidget(button)
    status = QLabel('Type what to find, and press Return.')
    results = RowList()
    results.setEmptyText('Nothing found yet.')
    results.setChooseAction(self._choose)
    replace, replacing = SearchField(), Button('Replace All')
    replace.setPlaceholderText('Replace with')
    replace.setKeyAction(Qt.Key.Key_Return, self.replaceAll)
    replace.setKeyAction(Qt.Key.Key_Enter, self.replaceAll)
    replacing.setAction(self.replaceAll)
    second = QHBoxLayout()
    second.addWidget(replace, 1)
    second.addWidget(replacing)
    replace.setVisible(False)
    replacing.setVisible(False)
    rows.addLayout(top)
    rows.addLayout(second)
    rows.addWidget(status)
    rows.addWidget(results, 1)
    self.__query_field__, self.__mask_field__ = query, mask
    self.__panel_boxes__, self.__panel_button__ = boxes, button
    self.__status_label__, self.__panel_results__ = status, results
    self.__replace_field__, self.__replace_button__ = replace, replacing

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _say(self, text: str, bad: bool = False) -> None:
    """Shows how the search goes, red when something is wrong."""
    self.__status_label__.setText(text)
    self.__status_label__.setStyleSheet('color: #ee6262;' if bad else '')

  def _stopTimer(self) -> None:
    """Stops the timer of the search."""
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None

  def _relative(self, path: str) -> str:
    """Gives a path from the folder open."""
    if self.__relative_source__ is None:
      return path
    return self.__relative_source__(path)

  def _showHits(self) -> None:
    """Shows the places found so far, if there are more."""
    search = self.__panel_search__
    hits = search.getHits()
    if len(hits) != self.__shown_count__:
      self.__shown_count__ = len(hits)
      rows, last = [], None
      counts = {}
      for hit in hits:
        counts[hit.getPath()] = counts.get(hit.getPath(), 0) + 1
      for hit in hits:
        if hit.getPath() != last:
          last = hit.getPath()
          rows.append(Row(self._relative(last), '%d found' % counts[last],
                          ('F', 'cyan'), hit, 0, True))
        text = hit.getText()
        stripped = text.lstrip()
        cut = len(text) - len(stripped)
        start = hit.getColumn() - cut
        places = range(max(0, start), max(0, start + hit.getLength()))
        rows.append(Row(stripped[:300], 'line %d' % hit.getLine(), None,
                        hit, 1, False, places))
      self.__panel_results__.setRows(rows, keep=True)
    text = '%d found in %d files, %d of %d files searched' % (
        len(hits), search.getMatchedFiles(), search.getSearched(),
        search.getTotal())
    if search.isCapped():
      text += '; stopped at %d' % FileSearch.LIMIT
    self._say(text)

  def _choose(self, row: Row) -> None:
    """Opens the file of a row at its place."""
    hit = row.getPayload()
    if self.__open_action__ is not None:
      self.__open_action__(hit.getPath(), hit.getLine(), hit.getColumn(),
                           hit.getLength())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """As high as the panels at the bottom."""
    return QSize(600, 220)

  def timerEvent(self, event: QTimerEvent) -> None:
    """Searches for a while, and shows what is found."""
    search = self.__panel_search__
    if search is None:
      self._stopTimer()
      return
    search.step(0.03)
    self._showHits()
    if search.isDone():
      self._stopTimer()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setQuery(self, text: str, regex: bool = False) -> None:
    """Sets what to find, and whether it is a regular expression."""
    self.__query_field__.setText(text)
    self.__query_field__.syncText()
    self.__panel_boxes__[2].setChecked(regex)

  def focusQuery(self) -> None:
    """Gives the field of what to find the keys."""
    self.__query_field__.setFocus()
    self.__query_field__.selectAll()

  def start(self) -> None:
    """Begins to search for what is in the field."""
    self._stopTimer()
    text = self.__query_field__.text()
    if not text:
      self._say('Type what to find, and press Return.')
      return
    case, words, regex = (box.isChecked() for box in self.__panel_boxes__)
    self._begin(TextSearch(text, case, words, regex))

  def findUsages(self, name: str) -> None:
    """Finds every place of a name in the files of Python, as Python
    reads it: not in strings or comments; see 'NameSearch'."""
    self._stopTimer()
    self.setReplaceMode(False)
    self.setQuery(name)
    for box, checked in zip(self.__panel_boxes__, (True, True, False)):
      box.setChecked(checked)
    self.__mask_field__.setText('*.py')
    self.__mask_field__.syncText()
    self._begin(NameSearch(name))

  def _begin(self, search: TextSearch) -> None:
    """Begins a search through the files the mask takes."""
    masks = [m.strip() for m in self.__mask_field__.text().split(',')
             if m.strip()]
    files = self.__files_source__() if self.__files_source__ else []
    if masks:
      files = [path for path in files if any(
          fnmatch.fnmatch(os.path.basename(path), m) for m in masks)]
    try:
      texts = {} if self.__texts_source__ is None else (
          self.__texts_source__())
      self.__panel_search__ = FileSearch(files, search, texts)
    except re.error as refusal:
      self.__panel_search__ = None
      self.__panel_results__.setRows([])
      self._say('Bad regex: %s' % refusal, True)
      return
    self.__panel_query__ = search
    self.__shown_count__ = -1
    self.__panel_results__.setRows([])
    self.__timer_id__ = self.startTimer(0)

  def replaceAll(self) -> None:
    """Gives the search, once done, the replacement and the files it
    found in to the action of Replace All; a search still running, or
    one of a name, is said to wait or to be no search of text."""
    search = self.__panel_query__
    if not self.isReplacing() or self.__replace_action__ is None:
      return
    if search is None or isinstance(search, NameSearch):
      self._say('Find the text to replace first.', True)
      return
    if self.isSearching():
      self._say('The search still runs; replace once it is done.', True)
      return
    paths = self.getFoundPaths()
    if not paths:
      self._say('Nothing found to replace.', True)
      return
    self.__replace_action__(search, self.__replace_field__.text(), paths)
