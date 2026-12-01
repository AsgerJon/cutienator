"""ProjectMaker makes the folder of a new project of CutiePy: checks its
name and place, and puts in it what the user asked for."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

from ._project_file import ProjectFile
from ._project_kind import ProjectKind
from ._project_templates import ProjectTemplates

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Sequence


class ProjectMaker:
  """
  A new project is a folder of a name in a folder where projects are
  kept. 'findProblem' tells what is wrong with a name and a place, in
  plain words, or None; 'make' makes the folder, of a kind, see
  'ProjectKind', with its project file, see 'ProjectFile', and, as
  asked:
  - the files and folders of roles, each from its first text, see
    'ProjectTemplates'; the license always, as every project needs one,
    under the license chosen;
  - 'main.py', a first script that greets, see 'MAIN', for Python;
  - '.gitignore' and a repository of git, by 'git init', where git is
    installed;
  - a virtual environment of Python in '.venv', by 'python -m venv',
    which takes some seconds; an environment of conda takes minutes,
    and is made in the panel Run once the project is open, see
    'EnvironmentManager'.
  'findPlace' gives where to make projects by default: the folder the
  last project opened is in, else the home folder.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findPlace(recent: Sequence[str]) -> str:
    """Gives where to make a project by default: the folder of the last
    project opened that still exists, else the home folder."""
    for folder in recent:
      parent = os.path.dirname(os.path.abspath(folder))
      if os.path.isdir(parent):
        return parent
    return os.path.expanduser('~')

  @staticmethod
  def hasGit() -> bool:
    """Tells whether git is installed."""
    return shutil.which('git') is not None

  @classmethod
  def findProblem(cls, name: str, place: str) -> Optional[str]:
    """Tells, in plain words, what keeps a project of a name from being
    made in a place, or None when nothing does."""
    if not name.strip():
      return 'Give the project a name.'
    if name != name.strip():
      return 'A name begins and ends with no space.'
    if not cls.NAME.match(name):
      return ('A name has letters, digits, spaces, dots, dashes and '
              'underscores only, and begins with a letter or a digit.')
    if not place.strip():
      return 'Choose where to make it.'
    if not os.path.isdir(place):
      return "'%s' is no folder." % place
    target = os.path.join(place, name)
    if os.path.exists(target) and (
        not os.path.isdir(target) or os.listdir(target)):
      return "'%s' is there already, and not empty." % target
    return None

  @classmethod
  def make(cls, name: str, place: str, main: bool = True,
           git: bool = False, venv: bool = False, kind: str = 'python',
           license: str = 'MIT', holder: str = '',
           roles: Sequence[str] = ('readme', 'gitignore'),
           manager: Optional[str] = None) -> List[str]:
    """
    Makes the folder of a project of a kind, and in it what is asked:
    the files and folders of the roles of the keys given, the license
    always, under a license by its name of SPDX and a holder; gives what
    was made, in plain words. The environment is made by 'manager',
    'venv' where 'venv' asks for one made now, else 'conda'.

    Raises
    ------

    ValueError
      The name or the place will not do, see 'findProblem'.
    OSError
      The folder or a file cannot be written, or git or Python refused.
    KeyError
      There is no kind of the name, or no text of the license.
    """
    problem = cls.findProblem(name, place)
    if problem is not None:
      raise ValueError(problem)
    #  An unknown kind or license is refused before anything is made.
    ProjectKind.getLabel(kind)
    ProjectTemplates.readLicense(license, holder or 'the holder')
    target = os.path.join(os.path.abspath(place), name)
    os.makedirs(target, exist_ok=True)
    made = ['the folder %s' % target]
    project = ProjectFile(target)
    project.setKind(kind)
    project.setManager(manager or ('venv' if venv else 'conda'))
    keys = [role.getKey() for role in project.getRoles()]
    wanted = ['license'] + [key for key in roles if key in keys]
    if git and 'gitignore' in keys:
      wanted.append('gitignore')
    for key in dict.fromkeys(wanted):
      path = project.findRolePath(key)
      if ProjectTemplates.makeFile(path, key, name, license, holder):
        made.append(os.path.relpath(path, target))
    project.save()
    if main and kind == 'python':
      with open(os.path.join(target, 'main.py'), 'w',
                encoding='utf-8') as file:
        file.write(cls.MAIN % name)
      made.append('main.py')
    if git:
      cls._run(['git', 'init', '-q'], target, 'git init')
      made.append('a git repository')
    if venv:
      cls._run([sys.executable, '-m', 'venv', '.venv'], target,
               'python -m venv')
      made.append('a virtual environment in .venv')
    return made

  @staticmethod
  def _run(arguments: List[str], folder: str, title: str) -> None:
    """
    Runs a program in a folder and waits for it.

    Raises
    ------

    OSError
      It cannot be started, or it ends with an error.
    """
    try:
      done = subprocess.run(arguments, cwd=folder, capture_output=True,
                            text=True, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as refusal:
      raise OSError('%s could not run: %s' % (title, refusal))
    if done.returncode:
      raise OSError('%s ended with %d: %s' % (
          title, done.returncode, (done.stderr or done.stdout).strip()))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAME = re.compile(r'^[A-Za-z0-9][A-Za-z0-9 ._-]*$')
  MAIN = '''"""The first script of %s."""
from __future__ import annotations


def main() -> None:
  """Greets."""
  print('Hello from CutiePy!')


if __name__ == '__main__':
  main()
'''

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
