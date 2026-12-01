"""GitHost knows the hosts of repositories, as GitHub, GitLab, Bitbucket
and Codeberg: the pages of a remote, and GitHub's own program 'gh'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import re
import shutil
import urllib.parse
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple


class GitHost:
  """
  The host of a remote of git, read from its address, which may be of
  HTTPS ('https://github.com/owner/name.git') or of SSH
  ('git@github.com:owner/name.git', 'ssh://git@host/owner/name'):

  - 'findWebUrl' gives the page of the repository; 'findBranchUrl',
    'findCommitUrl' and 'findRequestUrl' the page of a branch, of a
    commit, and the page that asks for a branch to be merged (a pull
    request on GitHub, Gitea, Forgejo and Codeberg, a merge request on
    GitLab, a pull request on Bitbucket), each as that host writes it;
    any other host is taken to write as GitHub does.
  - Where GitHub's program 'gh' is installed and signed in, it makes a
    repository on GitHub from the project and opens a pull request
    without the browser: 'planCreateRepository', 'planPullRequest'.
    Without it, the browser does both: 'NEW_REPOSITORY'.

  CutiePy keeps no password or token: git's helper of credentials, an
  agent of SSH, or 'gh' do.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def hasGh() -> bool:
    """Tells whether GitHub's program 'gh' is installed."""
    return shutil.which('gh') is not None

  @staticmethod
  def readAddress(url: str) -> Optional[Tuple[str, str]]:
    """Gives the host and the path of a repository, as ('github.com',
    'owner/name'), from the address of a remote; None where it is no
    address of a host, as a folder."""
    url = url.strip()
    found = re.match(r'^[\w.-]+@([\w.-]+):(?!//)(.+)$', url)
    if found:
      host, path = found.group(1), found.group(2)
    else:
      parsed = urllib.parse.urlparse(url)
      if parsed.scheme not in ('http', 'https', 'ssh', 'git') or (
          not parsed.hostname):
        return None
      host, path = parsed.hostname, parsed.path
    path = path.strip('/')
    if path.endswith('.git'):
      path = path[:-4]
    if not path:
      return None
    return host.lower(), path

  @classmethod
  def findName(cls, url: str) -> str:
    """Gives the name of the host of a remote, as 'GitHub'; the address
    of a host CutiePy does not know as it is."""
    read = cls.readAddress(url)
    if read is None:
      return 'the remote'
    for part, name in cls.NAMES:
      if part in read[0]:
        return name
    return read[0]

  @classmethod
  def findStyle(cls, url: str) -> str:
    """Gives how the host writes its pages: 'gitlab', 'bitbucket', or
    'github' for GitHub, Gitea, Forgejo, Codeberg and the rest."""
    read = cls.readAddress(url)
    host = read[0] if read else ''
    if 'gitlab' in host:
      return 'gitlab'
    if 'bitbucket' in host:
      return 'bitbucket'
    return 'github'

  @classmethod
  def findWebUrl(cls, url: str) -> Optional[str]:
    """Gives the page of the repository of a remote, or None."""
    read = cls.readAddress(url)
    if read is None:
      return None
    return 'https://%s/%s' % read

  @classmethod
  def findBranchUrl(cls, url: str, branch: str) -> Optional[str]:
    """Gives the page of a branch of the repository of a remote."""
    web = cls.findWebUrl(url)
    if web is None:
      return None
    quoted = urllib.parse.quote(branch, safe='/')
    style = cls.findStyle(url)
    if style == 'gitlab':
      return '%s/-/tree/%s' % (web, quoted)
    if style == 'bitbucket':
      return '%s/src/%s' % (web, quoted)
    return '%s/tree/%s' % (web, quoted)

  @classmethod
  def findCommitUrl(cls, url: str, hash_: str) -> Optional[str]:
    """Gives the page of a commit of the repository of a remote."""
    web = cls.findWebUrl(url)
    if web is None:
      return None
    style = cls.findStyle(url)
    if style == 'gitlab':
      return '%s/-/commit/%s' % (web, hash_)
    if style == 'bitbucket':
      return '%s/commits/%s' % (web, hash_)
    return '%s/commit/%s' % (web, hash_)

  @classmethod
  def findRequestUrl(cls, url: str, branch: str,
                     base: Optional[str] = None) -> Optional[str]:
    """Gives the page that asks for a branch to be merged, into a base
    branch where one is given, else into the one the host chooses."""
    web = cls.findWebUrl(url)
    if web is None:
      return None
    quote = urllib.parse.quote
    style = cls.findStyle(url)
    if style == 'gitlab':
      made = '%s/-/merge_requests/new?%s=%s' % (
          web, 'merge_request%5Bsource_branch%5D', quote(branch, safe=''))
      if base:
        made += '&merge_request%%5Btarget_branch%%5D=%s' % quote(base,
                                                               safe='')
      return made
    if style == 'bitbucket':
      made = '%s/pull-requests/new?source=%s' % (web, quote(branch, safe=''))
      if base:
        made += '&dest=%s' % quote(base, safe='')
      return made
    compared = '%s...%s' % (base, branch) if base else branch
    return '%s/compare/%s?expand=1' % (web, quote(compared, safe='/.'))

  @staticmethod
  def planCreateRepository(name: str, private: bool = True,
                           description: str = '') -> List[str]:
    """Gives the command of 'gh' that makes a repository on GitHub from
    the project, as its remote 'origin', and pushes to it."""
    command = ['gh', 'repo', 'create', name,
               '--private' if private else '--public', '--source', '.',
               '--remote', 'origin', '--push']
    if description:
      command += ['--description', description]
    return command

  @staticmethod
  def planPullRequest(base: Optional[str] = None) -> List[str]:
    """Gives the command of 'gh' that opens a pull request of the branch
    pushed, its title and words from its commits."""
    command = ['gh', 'pr', 'create', '--fill']
    if base:
      command += ['--base', base]
    return command

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAMES = (('github', 'GitHub'), ('gitlab', 'GitLab'),
           ('bitbucket', 'Bitbucket'), ('codeberg', 'Codeberg'))
  #  The page of GitHub that makes a repository, without 'gh'.
  NEW_REPOSITORY = 'https://github.com/new'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
