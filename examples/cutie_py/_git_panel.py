"""GitPanel is the panel Git of CutiePy: the files changed, committed
with a message, the history, and the branch against its remote."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from cutienator.QtCore import Qt
from cutienator.QtGui import QBrush
from cutienator.QtWidgets import QHBoxLayout, QLabel, QListWidget
from cutienator.QtWidgets import QListWidgetItem, QPlainTextEdit
from cutienator.QtWidgets import QStackedWidget, QTabWidget, QVBoxLayout
from cutienator.QtWidgets import QWidget

from ..cute_kit import Button, CheckBox, Theme
from ._git_repository import GitRepository

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Dict, List, Optional, Tuple

  from ._git_commit import GitCommit
  from ._git_file_state import GitFileState

  Run = Callable[[List[str], str], None]


class GitPanel(QWidget):
  """
  The panel Git, for the repository the folder open is in, see
  'GitRepository':

  - at the top, the branch checked out, how far it is ahead of and
    behind the branch it follows, and Fetch, Pull and Push, which run in
    the panel Run, see 'setRunAction';
  - Changes: the files that differ from the last commit, each with its
    letters and in the color of its change, checked to be committed (new
    files not tracked are not checked at first); a double click shows
    its changes, see 'setDiffAction'; Roll Back puts the files chosen
    back as the last commit has them; under them the message, Amend, and
    Commit and Commit and Push;
  - Log: the history of the branch, a double click showing a commit.

  Where the folder is in no repository, Create Git Repository makes one,
  see 'setCreateAction'. 'refresh' reads it all anew; the list is made
  anew only when what git says changed, so checks and the scroll stay.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The color of the theme of each kind of change.
  COLORS = {'modified': 'blue', 'added': 'green', 'deleted': 'muted',
            'renamed': 'cyan', 'untracked': 'orange', 'conflict': 'red'}

  #  Fallback Variables

  #  Private Variables
  __panel_folder__ = None
  __panel_repository__ = None
  __panel_pages__ = None
  __branch_label__ = None
  __change_list__ = None
  __message_field__ = None
  __amend_box__ = None
  __log_list__ = None
  __panel_states__ = None
  __panel_seen__ = None
  __panel_commits__ = None
  __panel_checked__ = None
  __run_action__ = None
  __diff_action__ = None
  __say_action__ = None
  __create_action__ = None
  __push_action__ = None
  #  Python keeps the buttons, or Qt's calls of their functions would
  #  find them gone.
  __panel_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRepository(self) -> Optional[GitRepository]:
    """Gives the repository shown, or None."""
    return self.__panel_repository__

  def getChangeList(self) -> QListWidget:
    """Gives the list of the files changed."""
    return self.__change_list__

  def getLogList(self) -> QListWidget:
    """Gives the list of the commits."""
    return self.__log_list__

  def getMessageField(self) -> QPlainTextEdit:
    """Gives the field of the message of the commit."""
    return self.__message_field__

  def getAmendBox(self) -> CheckBox:
    """Gives the box Amend."""
    return self.__amend_box__

  def getBranchText(self) -> str:
    """Gives what the top of the panel says of the branch."""
    return self.__branch_label__.text()

  def getStates(self) -> List[GitFileState]:
    """Gives the files changed, as last read."""
    return list(self.__panel_states__ or ())

  def getChecked(self) -> List[str]:
    """Gives the paths, relative to the top, of the files checked."""
    found = []
    changes = self.__change_list__
    for row in range(changes.count()):
      item = changes.item(row)
      if item.checkState() == Qt.CheckState.Checked:
        found.append(self.__panel_states__[row].getPath())
    return found

  def getSelected(self) -> List[str]:
    """Gives the paths, relative to the top, of the files selected, else
    those checked."""
    changes = self.__change_list__
    rows = [row for row in range(changes.count())
            if changes.item(row).isSelected()]
    if not rows:
      return self.getChecked()
    return [self.__panel_states__[row].getPath() for row in rows]

  def isRepository(self) -> bool:
    """Tells whether the folder is in a repository."""
    return self.__panel_repository__ is not None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFolder(self, folder: str) -> None:
    """Shows the repository a folder is in, and reads it."""
    self.__panel_folder__ = folder
    self.__panel_seen__ = None
    self.__panel_checked__ = {}
    self.refresh()

  def setRunAction(self, action: Run) -> None:
    """Sets the function given a command of git that reaches a remote,
    and a title, to run in the panel Run."""
    self.__run_action__ = action

  def setDiffAction(self, action: Callable[[str, str], None]) -> None:
    """Sets the function given a title and the text of a diff to show."""
    self.__diff_action__ = action

  def setSayAction(self, action: Callable[[str], None]) -> None:
    """Sets the function given a message for the status bar."""
    self.__say_action__ = action

  def setCreateAction(self, action: Callable[[], None]) -> None:
    """Sets the function that makes a repository in the folder."""
    self.__create_action__ = action

  def setPushAction(self, action: Callable[[], None]) -> None:
    """Sets the function that pushes the branch."""
    self.__push_action__ = action

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """The panel, of no folder yet."""
    super().__init__(parent)
    buttons = {}
    for key, text, action in (
        ('create', 'Create Git Repository', self._create),
        ('refresh', 'Refresh', self.refresh),
        ('fetch', 'Fetch', self.fetch),
        ('pull', 'Pull', self.pull),
        ('push', 'Push', self._push),
        ('rollback', 'Roll Back', self.rollBack),
        ('diff', 'Show Diff', self.showDiff),
        ('commit', 'Commit', lambda: self.commit(False)),
        ('commitPush', 'Commit and Push', lambda: self.commit(True))):
      button = Button(text)
      button.setAction(action)
      buttons[key] = button
    self.__panel_buttons__ = buttons
    none = QWidget()
    lonely = QVBoxLayout(none)
    told = QLabel('The folder is in no repository of git.')
    told.setWordWrap(True)
    lonely.addWidget(told)
    lonely.addWidget(buttons['create'])
    lonely.addStretch(1)
    some = QWidget()
    layout = QVBoxLayout(some)
    layout.setContentsMargins(4, 4, 4, 4)
    top = QHBoxLayout()
    branch = QLabel()
    top.addWidget(branch, 1)
    for key in ('refresh', 'fetch', 'pull', 'push'):
      top.addWidget(buttons[key])
    layout.addLayout(top)
    tabs = QTabWidget()
    changes = QListWidget()
    changes.setSelectionMode(QListWidget.SelectionMode.ExtendedSelection)
    changes.itemDoubleClicked.connect(self._showItemDiff)
    message = QPlainTextEdit()
    message.setPlaceholderText('The message of the commit: a line of what '
                               'it does, then why, after a blank line')
    message.setMaximumHeight(110)
    amend = CheckBox('Amend the last commit')
    page = QWidget()
    column = QVBoxLayout(page)
    column.setContentsMargins(0, 4, 0, 0)
    column.addWidget(changes, 1)
    row = QHBoxLayout()
    row.addWidget(buttons['diff'])
    row.addWidget(buttons['rollback'])
    row.addStretch(1)
    column.addLayout(row)
    column.addWidget(message)
    row = QHBoxLayout()
    row.addWidget(amend)
    row.addStretch(1)
    row.addWidget(buttons['commit'])
    row.addWidget(buttons['commitPush'])
    column.addLayout(row)
    tabs.addTab(page, 'Changes')
    log = QListWidget()
    log.itemDoubleClicked.connect(self._showItemCommit)
    tabs.addTab(log, 'Log')
    layout.addWidget(tabs, 1)
    pages = QStackedWidget()
    pages.addWidget(none)
    pages.addWidget(some)
    outer = QVBoxLayout(self)
    outer.setContentsMargins(0, 0, 0, 0)
    outer.addWidget(pages)
    self.__panel_pages__, self.__branch_label__ = pages, branch
    self.__change_list__, self.__message_field__ = changes, message
    self.__amend_box__, self.__log_list__ = amend, log
    self.__panel_states__, self.__panel_commits__ = [], []
    self.__panel_checked__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _say(self, text: str) -> None:
    """Tells a message, by the function of messages."""
    if self.__say_action__ is not None:
      self.__say_action__(text)

  def refresh(self) -> None:
    """Reads the repository anew: the branch, the files changed and the
    log; the lists are made anew only where they changed."""
    folder = self.__panel_folder__
    top = GitRepository.findTop(folder) if folder else None
    repository = self.__panel_repository__
    if top is None:
      self.__panel_repository__ = None
      self.__panel_pages__.setCurrentIndex(0)
      return
    if repository is None or repository.getTop() != top:
      repository = GitRepository(top)
      self.__panel_repository__ = repository
      self.__panel_seen__ = None
    self.__panel_pages__.setCurrentIndex(1)
    try:
      states = repository.readStatus()
      branch = repository.readBranch()
      tracking = repository.readTracking()
      commits = repository.readLog()
    except OSError as refusal:
      self.__branch_label__.setText(str(refusal))
      return
    seen = ([(s.getLetters(), s.getPath()) for s in states], branch,
            tracking, [c.getHash() for c in commits])
    if seen == self.__panel_seen__:
      return
    self.__panel_seen__ = seen
    self._showBranch(branch, tracking)
    self._fillChanges(states)
    self._fillLog(commits)

  def _showBranch(self, branch: Optional[str],
                  tracking: Optional[Tuple[str, int, int]]) -> None:
    """Shows the branch, and how far it is from the one it follows."""
    text = branch or 'HEAD detached'
    if tracking is None:
      text += '  (follows no branch of a remote)'
    else:
      upstream, ahead, behind = tracking
      text += '  ↑%d ↓%d  %s' % (ahead, behind, upstream)
    self.__branch_label__.setText(text)

  def _fillChanges(self, states: List[GitFileState]) -> None:
    """Makes the list of the files changed anew, the checks kept."""
    changes = self.__change_list__
    checked = self.__panel_checked__
    for row in range(changes.count()):
      old = self.__panel_states__[row].getPath()
      checked[old] = changes.item(row).checkState() == (
          Qt.CheckState.Checked)
    changes.clear()
    for state in states:
      item = QListWidgetItem('%s  %s' % (state.getLetters().replace(
          ' ', '·'), state.getPath()))
      item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
      wanted = checked.get(state.getPath(), not state.isUntracked())
      item.setCheckState(Qt.CheckState.Checked if wanted else
                         Qt.CheckState.Unchecked)
      kind = state.getKind()
      item.setForeground(QBrush(Theme.getColor(self.COLORS[kind])))
      before = state.getBefore()
      item.setToolTip(kind + (', from %s' % before if before else ''))
      changes.addItem(item)
    self.__panel_states__ = list(states)

  def _fillLog(self, commits: List[GitCommit]) -> None:
    """Makes the list of the commits anew."""
    log = self.__log_list__
    log.clear()
    for commit in commits:
      item = QListWidgetItem(commit.describe())
      item.setToolTip(commit.getHash())
      log.addItem(item)
    self.__panel_commits__ = list(commits)

  def commit(self, push: bool = False) -> bool:
    """Commits the files checked with the message, or amends the last
    commit; then pushes, with 'push'. Tells whether it committed."""
    repository = self.__panel_repository__
    if repository is None:
      return False
    paths = self.getChecked()
    amend = self.__amend_box__.isChecked()
    message = self.__message_field__.toPlainText().strip()
    if not paths and not amend:
      self._say('Check the files to commit.')
      return False
    try:
      repository.commit(message, paths, amend)
    except (ValueError, OSError) as refusal:
      self._say('Not committed: %s' % refusal)
      return False
    self.__message_field__.clear()
    self.__amend_box__.setChecked(False)
    self.__panel_checked__ = {}
    self.__panel_seen__ = None
    self.refresh()
    self._say('Committed %d file%s.' % (len(paths), '' if len(paths) == 1
                                         else 's'))
    if push:
      self._push()
    return True

  def rollBack(self) -> None:
    """Puts the files selected, else those checked, back as the last
    commit has them."""
    repository = self.__panel_repository__
    paths = self.getSelected()
    if repository is None or not paths:
      return
    try:
      repository.discard(paths)
    except (ValueError, OSError) as refusal:
      self._say('Not rolled back: %s' % refusal)
      return
    self.__panel_seen__ = None
    self.refresh()
    self._say('Rolled back %d file%s.' % (len(paths), '' if len(
        paths) == 1 else 's'))

  def showDiff(self) -> None:
    """Shows the changes of the first file selected or checked."""
    paths = self.getSelected()
    if paths:
      self._showDiffOf(paths[0])

  def _showDiffOf(self, path: str) -> None:
    """Shows the changes of a file, by the function of diffs."""
    repository = self.__panel_repository__
    if repository is None or self.__diff_action__ is None:
      return
    try:
      text = repository.readDiff(os.path.join(repository.getTop(), path))
    except OSError as refusal:
      self._say(str(refusal))
      return
    self.__diff_action__("'%s' against the last commit" % path, text)

  def _showItemDiff(self, item: QListWidgetItem) -> None:
    """Shows the changes of the file double clicked."""
    row = self.__change_list__.row(item)
    if 0 <= row < len(self.__panel_states__):
      self._showDiffOf(self.__panel_states__[row].getPath())

  def _showItemCommit(self, item: QListWidgetItem) -> None:
    """Shows the commit double clicked."""
    row = self.__log_list__.row(item)
    repository = self.__panel_repository__
    if repository is None or self.__diff_action__ is None or not (
        0 <= row < len(self.__panel_commits__)):
      return
    commit = self.__panel_commits__[row]
    self.__diff_action__('Commit %s: %s' % (commit.getShort(),
                                            commit.getSubject()),
                         repository.showCommit(commit.getHash()))

  def _create(self) -> None:
    """Makes a repository, by the function that makes one."""
    if self.__create_action__ is not None:
      self.__create_action__()

  def _push(self) -> None:
    """Pushes the branch, by the function that pushes."""
    if self.__push_action__ is not None:
      self.__push_action__()

  def fetch(self) -> None:
    """Fetches every remote, in the panel Run."""
    self._runRemote('fetch')

  def pull(self) -> None:
    """Brings the branch up to the one it follows, in the panel Run."""
    self._runRemote('pull')

  def _runRemote(self, what: str) -> None:
    """Fetches or pulls in the panel Run."""
    repository = self.__panel_repository__
    if repository is None or self.__run_action__ is None:
      return
    command = repository.planFetch() if what == 'fetch' else (
        repository.planPull())
    self.__run_action__(command, 'git %s' % what)
