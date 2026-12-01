"""RitualDialog shows the rituals a cute method calls: what each calls of
Qt, and how it stands on each system by the scrolls of the four
horsemen."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import Qt
from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel, QSplitter
from cutienator.QtWidgets import QTextBrowser, QVBoxLayout

from ..cute_kit import Button, Row, RowList
from ._ritual_facts import RitualFacts

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, List, Optional, Tuple

  from cutienator.QtWidgets import QWidget

  from ._ritual_facts import Facts
  from ._ritual_finder import RitualFinder, Use
  from ._scroll_reader import ScrollReader

  OpenAction = Callable[[str, int, int], None]
  ScrollsAction = Callable[[], Optional[ScrollReader]]


class RitualDialog(QDialog):
  """
  The rituals of a cute method, or one ritual, a row each for each
  part whose sigil files list it: the function of Qt it calls, and a
  mark for each system, '✓' where the library there offers it, '✗'
  where it was left out, '–' where the system builds no such file, '?'
  where no scroll tells; beside them all that is known of the ritual
  current, and the cute methods that call it.

  'Open Ritual' opens the ritual file at it, 'Open Sigil' the sigil
  file, 'Open Cute Method' the first cute method that calls it; the
  window does the opening, see 'setOpenAction'. 'Scrolls...' asks the
  window for other scrolls, see 'setScrollsAction', and reads them.
  The dialog stays open beside the editors.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findBadge(facts: Facts) -> Tuple[str, str]:
    """Gives the badge of a row: red where a system left the ritual
    out, yellow where a system is not known, else green."""
    states = [state for _, _, state, _ in facts['states']]
    if facts['line'] is None or 'left out' in states:
      return '✗', 'red'
    if 'unknown' in states:
      return '?', 'yellow'
    return 'R', 'green'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __dialog_finder__ = None
  __dialog_scrolls__ = None
  __open_action__ = None
  __scrolls_action__ = None
  __ritual_names__ = None
  __ritual_part__ = None
  __ritual_facts__ = None
  __ritual_uses__ = None
  __dialog_title__ = None
  __ritual_list__ = None
  __ritual_view__ = None
  __scrolls_label__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFinder(self) -> RitualFinder:
    """
    Gives the finder of the rituals of the project.

    Raises
    ------

    MissingVariable
      'setFinder' has not been called.
    """
    if self.__dialog_finder__ is None:
      raise MissingVariable(self, '__dialog_finder__', object)
    return self.__dialog_finder__

  def getScrolls(self) -> Optional[ScrollReader]:
    """Gives the scrolls read, or None where none were found."""
    return self.__dialog_scrolls__

  def getRitualList(self) -> RowList:
    """Gives the list of the rituals, a row for each."""
    return self.__ritual_list__

  def getRitualView(self) -> QTextBrowser:
    """Gives the view of what is known of the ritual current."""
    return self.__ritual_view__

  def getFacts(self) -> List[Facts]:
    """Gives what is known of each row, in the order of the rows."""
    return list(self.__ritual_facts__ or ())

  def getCurrentFacts(self) -> Optional[Facts]:
    """Gives what is known of the ritual current, or None."""
    row = self.__ritual_list__.getCurrent()
    return None if row is None else row.getPayload()

  def getUses(self) -> List[Use]:
    """Gives the cute methods that call the ritual current, as
    'RitualFinder.findUses' gives them."""
    return list(self.__ritual_uses__ or ())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFinder(self, finder: RitualFinder) -> None:
    """Sets the finder of the rituals of the project."""
    self.__dialog_finder__ = finder

  def setScrolls(self, scrolls: Optional[ScrollReader]) -> None:
    """Sets the scrolls the states are read from, and shows them anew."""
    self.__dialog_scrolls__ = scrolls
    if scrolls is None:
      self.__scrolls_label__.setText('No scrolls of the four horsemen are '
                                     'found; Scrolls... chooses them.')
    else:
      self.__scrolls_label__.setText('Scrolls: %s (%s)' % (
          scrolls.getFolder(), ', '.join(scrolls.getSystems()) or 'none'))
    if self.__ritual_names__ is not None:
      self.showRituals(self.__ritual_names__, self.__ritual_part__,
                       self.__dialog_title__.text())

  def setOpenAction(self, action: OpenAction) -> None:
    """Sets what opens a file at a line, from 1, and a column."""
    self.__open_action__ = action

  def setScrollsAction(self, action: ScrollsAction) -> None:
    """Sets what asks for other scrolls, giving them or None."""
    self.__scrolls_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showFacts(self, row: Row) -> None:
    """The list made a ritual current: all known of it is shown, and the
    cute methods that call it are found."""
    facts = row.getPayload()
    finder = self.getFinder()
    uses = finder.findUses(facts['name'], [facts['part']])
    self.__ritual_uses__ = uses
    text = RitualFacts.writeTip([facts], facts['name'])
    if uses:
      called = ['%s, %s:%d' % (where or '(module)', os.path.relpath(
          path, finder.getPackageFolder()), line)
                for path, line, where in uses]
      text += '<br><b>Called by</b><br>%s' % '<br>'.join(called)
    else:
      text += '<br><b>No cute class calls it.</b>'
    self.__ritual_view__.setHtml(text)

  def _open(self, kind: str) -> None:
    """A button of opening was clicked: the file it names opens."""
    facts = self.getCurrentFacts()
    if facts is None or self.__open_action__ is None:
      return
    if kind == 'ritual' and facts['line'] is not None:
      self.__open_action__(facts['ritualFile'], facts['line'],
                           facts['column'])
    elif kind == 'sigil':
      self.__open_action__(facts['sigilFile'], facts['sigilLine'], 0)
    elif kind == 'cute' and self.__ritual_uses__:
      path, line, _ = self.__ritual_uses__[0]
      self.__open_action__(path, line, 0)

  def _chooseScrolls(self) -> None:
    """'Scrolls...' was clicked: the window asks for other scrolls."""
    if self.__scrolls_action__ is None:
      return
    scrolls = self.__scrolls_action__()
    if scrolls is not None:
      self.setScrolls(scrolls)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The dialog, with no rituals until 'showRituals'."""
    super().__init__(parent)
    self.setWindowTitle('Rituals')
    self.resize(900, 560)
    title = QLabel('No ritual.')
    scrollsLabel = QLabel('')
    scrollsLabel.setWordWrap(True)
    rituals = RowList()
    rituals.setEmptyText('No sigil file lists a ritual of this.')
    rituals.setCurrentAction(self._showFacts)
    rituals.setChooseAction(lambda row: self._open('ritual'))
    view = QTextBrowser()
    splitter = QSplitter(Qt.Orientation.Vertical)
    splitter.addWidget(rituals)
    splitter.addWidget(view)
    splitter.setSizes([220, 340])
    buttons = []
    row = QHBoxLayout()
    for text, action in (
        ('Open Ritual', lambda: self._open('ritual')),
        ('Open Sigil', lambda: self._open('sigil')),
        ('Open Cute Method', lambda: self._open('cute')),
        ('Scrolls...', self._chooseScrolls),
        ('Close', self.reject)):
      button = Button(text)
      button.setAction(action)
      buttons.append(button)
      row.addWidget(button)
      if text == 'Open Cute Method':
        row.addStretch(1)
    rows = QVBoxLayout(self)
    rows.addWidget(title)
    rows.addWidget(scrollsLabel)
    rows.addWidget(splitter, 1)
    rows.addLayout(row)
    self.__dialog_title__ = title
    self.__scrolls_label__ = scrollsLabel
    self.__ritual_list__ = rituals
    self.__ritual_view__ = view
    self.__dialog_buttons__ = buttons

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def showRituals(self, names: List[str], part: Optional[str],
                  title: str) -> None:
    """Shows rituals by name, the sigil files of a part asked first,
    under a title."""
    self.__ritual_names__ = list(names)
    self.__ritual_part__ = part
    self.__dialog_title__.setText(title)
    found = []
    for name in names:
      found.extend(RitualFacts.collect(self.getFinder(),
                                       self.__dialog_scrolls__, name, part))
    self.__ritual_facts__ = found
    rows = []
    for facts in found:
      text = facts['signature'] or facts['name']
      if facts['line'] is None:
        text = '%s (not defined)' % text
      rows.append(Row(text, '%s   %s' % (
          RitualFacts.writeMarks(facts), facts['part']),
                      self.findBadge(facts), facts))
    self.__ritual_list__.setRows(rows)
    if rows:
      self._showFacts(rows[0])
    else:
      self.__ritual_uses__ = []
      self.__ritual_view__.setHtml('')
