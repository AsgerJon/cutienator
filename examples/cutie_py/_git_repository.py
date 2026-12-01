"""GitRepository asks git about a repository and changes it: the files
changed, staging and commits, the log, branches and remotes."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import shutil
import subprocess
from typing import TYPE_CHECKING

from ._git_commit import GitCommit
from ._git_file_state import GitFileState

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, List, Optional, Sequence, Tuple


class GitRepository:
  """
  A repository of git, by the folder at its top, asked and changed
  through the program git, which must be installed:

  - 'readStatus' gives the files that differ from the last commit, see
    'GitFileState'; 'stage', 'unstage' and 'discard' change them;
    'commit' commits the files chosen, as they are in the folder, new
    ones too, with a message, or amends the last commit;
  - 'readLog' gives the history, see 'GitCommit'; 'showCommit' a
    commit whole; 'readDiff' the changes of a file;
  - 'readBranches', 'createBranch', 'switchBranch' and 'deleteBranch'
    for the branches; 'readRemotes' and 'addRemote' for the remotes;
    'readTracking' how far the branch is ahead of and behind the one it
    follows;
  - 'planFetch', 'planPull', 'planPush' and 'planClone' give the
    commands that reach a remote, run in the panel Run, as they take a
    while and may need a password; see 'findNetworkEnvironment'.

  What git refuses raises 'OSError' with git's own words.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def hasGit() -> bool:
    """Tells whether git is installed."""
    return shutil.which('git') is not None

  @classmethod
  def runIn(cls, folder: str, *arguments: str,
            check: bool = True) -> str:
    """
    Runs git in a folder and gives what it wrote.

    Raises
    ------

    OSError
      git is not installed, does not end in time, or refuses, with git's
      own words; unless 'check' is off, when what it wrote is given
      anyway.
    """
    try:
      done = subprocess.run(['git'] + list(arguments), cwd=folder,
                            capture_output=True, timeout=cls.TIMEOUT,
                            env=cls.findEnvironment())
    except (OSError, subprocess.TimeoutExpired) as refusal:
      raise OSError('git could not run: %s' % refusal)
    output = done.stdout.decode('utf-8', 'replace')
    if done.returncode and check:
      words = done.stderr.decode('utf-8', 'replace').strip() or output
      raise OSError('git %s: %s' % (arguments[0], words.strip()))
    return output

  @staticmethod
  def findEnvironment() -> Dict[str, str]:
    """Gives the environment git runs in: this one, git's words in
    English, as they are read here, and no pager."""
    made = dict(os.environ)
    made.update(LC_ALL='C', LANG='C', GIT_PAGER='cat', PAGER='cat')
    return made

  @classmethod
  def findNetworkEnvironment(cls) -> Dict[str, str]:
    """Gives the environment of a command that reaches a remote: git
    asks for no password in a terminal, which the panel Run is not, but
    fails at once, so that the helper of credentials of git, an agent of
    SSH or 'gh auth setup-git' answers instead."""
    made = dict(os.environ)
    made.update(GIT_TERMINAL_PROMPT='0', GIT_PAGER='cat')
    return made

  @classmethod
  def findTop(cls, path: str) -> Optional[str]:
    """Gives the folder at the top of the repository a path is in, or
    None where it is in none or git is not installed."""
    folder = path if os.path.isdir(path) else os.path.dirname(path)
    if not cls.hasGit() or not os.path.isdir(folder):
      return None
    try:
      top = cls.runIn(folder, 'rev-parse', '--show-toplevel').strip()
    except OSError:
      return None
    return os.path.normpath(top) if top else None

  @classmethod
  def init(cls, folder: str) -> GitRepository:
    """
    Makes a repository in a folder, of the branch 'main', and gives it.

    Raises
    ------

    OSError
      git is not installed or refuses.
    """
    cls.runIn(folder, 'init', '-q', '-b', 'main')
    return cls(folder)

  @staticmethod
  def planClone(url: str, folder: str) -> List[str]:
    """Gives the command that clones a repository into a folder."""
    return ['git', 'clone', '--progress', url, folder]

  @staticmethod
  def readStatusText(text: str) -> List[GitFileState]:
    """Gives the files of what 'git status --porcelain=v1 -z' wrote."""
    states, parts, index = [], text.split('\0'), 0
    while index < len(parts):
      part = parts[index]
      index += 1
      if len(part) < 4:
        continue
      letters, path = part[:2], part[3:]
      before = None
      if 'R' in letters or 'C' in letters:
        before = parts[index] if index < len(parts) else None
        index += 1
      states.append(GitFileState(letters, path, before))
    return states

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The seconds a command that stays here may take.
  TIMEOUT = 60
  #  The separators of the fields and the commits of the log.
  FIELD, RECORD = '\x1f', '\x1e'

  #  Fallback Variables

  #  Private Variables
  __repository_top__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getTop(self) -> str:
    """Gives the folder at the top of the repository."""
    return self.__repository_top__

  def run(self, *arguments: str, check: bool = True) -> str:
    """Runs git at the top of the repository, see 'runIn'."""
    return self.runIn(self.__repository_top__, *arguments, check=check)

  def readStatus(self) -> List[GitFileState]:
    """
    Gives the files that differ from the last commit, those not tracked
    too, each file of a new folder by itself.

    Raises
    ------

    OSError
      git refuses.
    """
    return self.readStatusText(self.run(
        'status', '--porcelain=v1', '-z', '--untracked-files=all'))

  def readBranch(self) -> Optional[str]:
    """Gives the branch checked out, or None where HEAD is detached."""
    name = self.run('branch', '--show-current').strip()
    return name or None

  def readBranches(self) -> Tuple[List[str], List[str]]:
    """Gives the local branches and those of the remotes."""
    local = self.run('branch', '--format=%(refname:short)').split()
    remote = [name for name in self.run(
        'branch', '-r', '--format=%(refname:short)').split()
        if not name.endswith('/HEAD') and '/' in name]
    return local, remote

  def readRemotes(self) -> Dict[str, str]:
    """Gives the remotes by their names, each with the address it is
    fetched from."""
    remotes = {}
    for line in self.run('remote', '-v').splitlines():
      parts = line.split()
      if len(parts) == 3 and parts[2] == '(fetch)':
        remotes[parts[0]] = parts[1]
    return remotes

  def readTracking(self) -> Optional[Tuple[str, int, int]]:
    """Gives the branch the branch checked out follows, and how many
    commits it is ahead of it and behind it; None where it follows
    none."""
    upstream = self.run('rev-parse', '--abbrev-ref', '--symbolic-full-name',
                        '@{upstream}', check=False).strip()
    if not upstream or upstream.startswith('fatal') or ' ' in upstream:
      return None
    counts = self.run('rev-list', '--left-right', '--count',
                      '%s...HEAD' % upstream, check=False).split()
    if len(counts) != 2:
      return upstream, 0, 0
    return upstream, int(counts[1]), int(counts[0])

  def readLog(self, limit: int = 200) -> List[GitCommit]:
    """Gives the last commits of the branch checked out, the newest
    first; none in a repository of no commit."""
    if not self.hasCommits():
      return []
    pretty = self.FIELD.join(('%H', '%h', '%an', '%aI', '%D', '%s'))
    text = self.run('log', '--max-count=%d' % limit,
                    '--pretty=format:%s%s' % (pretty, self.RECORD))
    commits = []
    for record in text.split(self.RECORD):
      fields = record.strip('\n').split(self.FIELD)
      if len(fields) != 6:
        continue
      names = [name.strip() for name in fields[4].split(',')
               if name.strip()]
      commits.append(GitCommit(fields[0], fields[1], fields[2], fields[3],
                               fields[5], names))
    return commits

  def hasCommits(self) -> bool:
    """Tells whether the repository has a commit."""
    return bool(self.run('rev-parse', '--verify', '-q', 'HEAD',
                         check=False).strip())

  def showCommit(self, hash_: str) -> str:
    """Gives a commit whole: its message, the files it changed, and its
    changes."""
    return self.run('show', '--stat', '--patch', '--format=fuller', hash_)

  def readDiff(self, path: str) -> str:
    """Gives the changes of a file since the last commit, staged or not;
    a file not tracked whole, as added."""
    relative = self._relative(path)
    tracked = self.run('ls-files', '--error-unmatch', '--', relative,
                       check=False).strip()
    if not tracked:
      return self.run('diff', '--no-index', '--', os.devnull, relative,
                      check=False)
    head = 'HEAD' if self.hasCommits() else '--cached'
    return self.run('diff', head, '--', relative)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, top: str) -> None:
    """The repository at the top of a folder; see 'findTop'."""
    self.__repository_top__ = os.path.normpath(os.path.abspath(top))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _relative(self, path: str) -> str:
    """Gives a path relative to the top, as git takes it."""
    if not os.path.isabs(path):
      return path
    return os.path.relpath(path, self.__repository_top__)

  def readStage(self, path: str, stage: int) -> Optional[str]:
    """Gives a file as a stage of a merge in conflict has it, 1 the
    base, 2 ours, 3 theirs, or None where that stage has no such file,
    as where one side added it."""
    relative = os.path.relpath(os.path.abspath(path), self.getTop())
    try:
      return self.run('show', ':%d:%s' % (stage, relative.replace(
          os.sep, '/')))
    except OSError:
      return None

  def readConflicts(self) -> List[str]:
    """
    Gives the full paths of the files a merge left in conflict.

    Raises
    ------

    OSError
      git refuses.
    """
    return [os.path.join(self.getTop(), state.getPath())
            for state in self.readStatus() if state.isConflict()]

  def stage(self, paths: Sequence[str]) -> None:
    """Puts files as they are into the index, new and deleted ones too."""
    if paths:
      self.run('add', '-A', '--', *[self._relative(p) for p in paths])

  def unstage(self, paths: Sequence[str]) -> None:
    """Takes files out of the index, as the last commit has them; the
    folder keeps them as they are."""
    if not paths:
      return
    relative = [self._relative(p) for p in paths]
    if self.hasCommits():
      self.run('restore', '--staged', '--', *relative)
    else:
      self.run('rm', '--cached', '-q', '--', *relative)

  def discard(self, paths: Sequence[str]) -> None:
    """
    Puts tracked files back as the last commit has them, in the index
    and the folder: their changes are lost.

    Raises
    ------

    ValueError
      A file is not tracked: there is nothing to put it back to.
    """
    states = {state.getPath(): state for state in self.readStatus()}
    relative = [self._relative(p).replace(os.sep, '/') for p in paths]
    for path in relative:
      if path in states and states[path].isUntracked():
        raise ValueError("'%s' is not tracked: git has nothing to put it "
                         "back to; delete it instead." % path)
    if relative:
      self.run('restore', '--staged', '--worktree', '--source=HEAD', '--',
               *relative)

  def commit(self, message: str, paths: Optional[Sequence[str]] = None,
             amend: bool = False) -> str:
    """
    Commits the files given as they are in the folder, new and deleted
    ones too, or what the index holds where none are given; with
    'amend', into the last commit instead. Gives git's words.

    Raises
    ------

    ValueError
      The message is empty, and it does not amend.
    OSError
      git refuses, as when there is nothing to commit, or a hook of the
      repository fails.
    """
    if not message.strip() and not amend:
      raise ValueError('A commit needs a message.')
    arguments = ['commit', '-m', message] if message.strip() else [
        'commit', '--no-edit']
    if amend:
      arguments.append('--amend')
    if paths:
      self.stage(paths)
      arguments += ['--'] + [self._relative(p) for p in paths]
    return self.run(*arguments)

  def createBranch(self, name: str, switch: bool = True) -> None:
    """Makes a branch at the commit checked out, and switches to it
    unless asked not to."""
    if switch:
      self.run('switch', '-c', name)
    else:
      self.run('branch', name)

  def switchBranch(self, name: str) -> None:
    """Switches to a branch; one of a remote, as 'origin/fix', becomes a
    local branch that follows it."""
    local, remote = self.readBranches()
    if name in remote and name.split('/', 1)[1] not in local:
      self.run('switch', '--track', name)
    else:
      self.run('switch', name)

  def deleteBranch(self, name: str, force: bool = False) -> None:
    """Deletes a local branch; one not merged only with 'force'."""
    self.run('branch', '-D' if force else '-d', name)

  def addRemote(self, name: str, url: str) -> None:
    """Adds a remote of a name and address."""
    self.run('remote', 'add', name, url)

  def planFetch(self) -> List[str]:
    """Gives the command that fetches every remote."""
    return ['git', 'fetch', '--all', '--prune', '--progress']

  def planPull(self) -> List[str]:
    """Gives the command that brings the branch up to the one it
    follows, refusing to make a merge commit."""
    return ['git', 'pull', '--ff-only', '--progress']

  def planPush(self) -> List[str]:
    """
    Gives the command that pushes the branch checked out: to the branch
    it follows, or, where it follows none, to a branch of its name on
    the first remote, which it then follows.

    Raises
    ------

    ValueError
      HEAD is detached, or there is no remote.
    """
    branch = self.readBranch()
    if branch is None:
      raise ValueError('HEAD is detached: switch to a branch to push.')
    if self.readTracking() is not None:
      return ['git', 'push', '--progress']
    remotes = list(self.readRemotes())
    if not remotes:
      raise ValueError('The repository has no remote to push to: add one, '
                       'Git > Add Remote, or make one on GitHub.')
    remote = 'origin' if 'origin' in remotes else remotes[0]
    return ['git', 'push', '--progress', '-u', remote, branch]
