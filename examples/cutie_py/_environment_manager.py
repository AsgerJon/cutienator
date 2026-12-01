"""EnvironmentManager finds and makes the environment of Python of a
project: by conda or mamba from conda-forge, by venv and pip, or a
Python of the user's own."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  from ._project_file import ProjectFile


class EnvironmentManager:
  """
  The environment of Python of a project, as its 'ProjectFile' says it
  is made:

  - 'conda', the default: an environment of conda in '.conda' in the
    project, made from its 'environment.yml' by mamba, micromamba or
    conda, the first found, then the requirements of pip installed into
    it where the project has them. The file CutiePy writes takes
    packages from conda-forge alone ('nodefaults'): Anaconda's own
    channels are free only for organizations of fewer than 200 people,
    and 'findLicenseNote' says so of a file that asks for them.
  - 'venv', for the advanced: Python's own virtual environment in
    '.venv', made by the Python CutiePy runs on, the requirements of pip
    installed into it.
  - 'interpreter', for the advanced: a Python of the user's own, by its
    path; nothing is made.

  'findInterpreter' gives the Python the project runs with, 'planSetup'
  the steps that make or update its environment, as 'SetupRunner' runs
  them, and 'writeEnvironment' the variables a run needs, as an
  activation would set them.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isWindows() -> bool:
    """Tells whether this is Windows."""
    return sys.platform in ('win32', 'cygwin')

  @classmethod
  def findConda(cls) -> Optional[str]:
    """Gives the program that makes environments of conda: the one the
    variables of an active conda name, else mamba, conda or micromamba
    on the path, else in the usual folders of Miniforge, Miniconda and
    Anaconda; None where there is none."""
    for name in ('MAMBA_EXE', 'CONDA_EXE'):
      found = os.environ.get(name)
      if found and os.path.isfile(found):
        return found
    for tool in cls.TOOLS:
      found = shutil.which(tool)
      if found:
        return found
    home = os.path.expanduser('~')
    for base in cls.BASES:
      for tool in cls.TOOLS:
        if cls.isWindows():
          places = [os.path.join(home, base, 'Scripts', tool + '.exe'),
                    os.path.join(home, base, 'condabin', tool + '.bat'),
                    os.path.join(home, base, 'Library', 'bin',
                                 tool + '.exe')]
        else:
          places = [os.path.join(home, base, 'bin', tool)]
        for place in places:
          if os.path.isfile(place):
            return place
    return None

  @staticmethod
  def findStyle(tool: str) -> str:
    """Gives how a program of conda is spoken to: 'micro' for micromamba
    and mamba 2 or later ('create -y -p -f'), 'conda' for conda and the
    older mamba ('env create -p -f')."""
    name = os.path.basename(tool).lower()
    if name.startswith('micromamba'):
      return 'micro'
    if not name.startswith('mamba'):
      return 'conda'
    try:
      done = subprocess.run([tool, '--version'], capture_output=True,
                            text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
      return 'conda'
    first = (done.stdout or '').strip().split('\n')[0]
    found = re.search(r'(\d+)\.\d+', first)
    return 'micro' if found and int(found.group(1)) >= 2 else 'conda'

  @classmethod
  def findPrefix(cls, project: ProjectFile) -> str:
    """Gives the folder of the environment CutiePy makes for a project:
    '.conda' by conda, '.venv' by venv."""
    name = '.venv' if project.getManager() == 'venv' else '.conda'
    return os.path.join(project.getRoot(), name)

  @classmethod
  def findPython(cls, prefix: str, venv: bool) -> str:
    """Gives where the Python of an environment is, there or not."""
    if cls.isWindows():
      if venv:
        return os.path.join(prefix, 'Scripts', 'python.exe')
      return os.path.join(prefix, 'python.exe')
    return os.path.join(prefix, 'bin', 'python')

  @classmethod
  def findInterpreter(cls, project: ProjectFile) -> Optional[str]:
    """Gives the Python a project runs with, where it is there: that of
    its environment, or the user's own; None where it is not made yet or
    not set."""
    if project.getManager() == 'interpreter':
      path = project.getInterpreter()
      return path if path and os.path.isfile(path) else None
    python = cls.findPython(cls.findPrefix(project),
                            project.getManager() == 'venv')
    return python if os.path.isfile(python) else None

  @classmethod
  def findLicenseNote(cls, project: ProjectFile) -> Optional[str]:
    """Gives a warning where the environment of conda of a project asks
    for Anaconda's own channels, else None."""
    if project.getManager() != 'conda':
      return None
    path = project.findExisting('condaEnvironment') if (
        project.getKind() == 'python') else None
    if path is None:
      return None
    with open(path, encoding='utf-8') as file:
      text = file.read()
    channels = cls.readChannels(text)
    asked = [name for name in channels if name in cls.ANACONDA or (
        'repo.anaconda.com' in name)]
    why = ("Anaconda's channels are free only for organizations of fewer "
           "than 200 people; conda-forge is free for everyone: list "
           "'conda-forge' and 'nodefaults' under 'channels'.")
    name = os.path.basename(path)
    if asked:
      return '%s asks for %s. %s' % (name, ', '.join(asked), why)
    if 'nodefaults' not in channels:
      return ("%s does not keep Anaconda's channels out, which conda may "
              "add as it is set. %s" % (name, why))
    return None

  @staticmethod
  def hasRequirements(path: str) -> bool:
    """Tells whether a file of requirements of pip names a package: pip
    refuses one that names none."""
    with open(path, encoding='utf-8') as file:
      return any(line.split('#', 1)[0].strip() for line in file)

  @staticmethod
  def readChannels(text: str) -> List[str]:
    """Gives the channels an 'environment.yml' lists, as written."""
    channels, inside = [], False
    for line in text.splitlines():
      stripped = line.split('#', 1)[0].rstrip()
      if not stripped:
        continue
      if not line[:1].isspace():
        inside = stripped.startswith('channels:')
        continue
      if inside and stripped.lstrip().startswith('-'):
        channels.append(stripped.lstrip()[1:].strip().strip('\'"'))
    return channels

  @classmethod
  def planSetup(cls, project: ProjectFile,
                tool: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Gives the steps that make the environment of a project, or update
    it where it is made, each a title, a command and the folder it runs
    in, as 'SetupRunner' takes them; the requirements of pip only where
    the file names a package.

    Raises
    ------

    ValueError
      The project is not of Python; it has no 'environment.yml' for
      conda; no program of conda is found; or it runs with a Python of
      the user's own, which CutiePy does not make.
    """
    if project.getKind() != 'python':
      raise ValueError('Only a project of Python has an environment of '
                       'Python; choose the kind in Project Structure.')
    root, manager = project.getRoot(), project.getManager()
    prefix = cls.findPrefix(project)
    requirements = project.findExisting('pipRequirements')
    steps = []
    if manager == 'interpreter':
      raise ValueError('The project runs with a Python of your own, which '
                       'CutiePy does not make: install into it yourself.')
    if manager == 'venv':
      if not os.path.isfile(cls.findPython(prefix, True)):
        steps.append(cls._step('Make the virtual environment', [
            sys.executable, '-m', 'venv', prefix], root))
    else:
      environment = project.findExisting('condaEnvironment')
      if environment is None:
        raise ValueError('An environment of conda is made from '
                         'environment.yml: make it in Project Structure '
                         'first.')
      tool = tool or cls.findConda()
      if tool is None:
        raise ValueError('There is no mamba, micromamba or conda here. '
                         'Install Miniforge (https://conda-forge.org/'
                         'download/), or choose venv in Project '
                         'Structure.')
      made = os.path.isfile(cls.findPython(prefix, False))
      if cls.findStyle(tool) == 'micro':
        verb = 'install' if made else 'create'
        command = [tool, verb, '-y', '-p', prefix, '-f', environment]
      elif made:
        command = [tool, 'env', 'update', '-p', prefix, '-f',
                   environment, '--prune']
      else:
        command = [tool, 'env', 'create', '-p', prefix, '-f',
                   environment]
      steps.append(cls._step(
          ('Update' if made else 'Make') + ' the environment of conda',
          command, root))
    if requirements is not None and cls.hasRequirements(requirements):
      python = cls.findPython(prefix, manager == 'venv')
      steps.append(cls._step('Install the requirements of pip', [
          python, '-m', 'pip', 'install', '-r', requirements], root))
    return steps

  @staticmethod
  def _step(title: str, command: List[str], folder: str
            ) -> Dict[str, Any]:
    """Gives a step of a setup."""
    return {'title': title, 'command': list(command), 'folder': folder}

  @classmethod
  def writeCommand(cls, steps: List[Dict[str, Any]]) -> Tuple[str,
                                                               List[str]]:
    """Gives the program and its arguments that run steps one after
    another in the panel Run, see 'SetupRunner'."""
    return sys.executable, ['-I', cls.RUNNER, json.dumps(steps)]

  @classmethod
  def writeEnvironment(cls, project: ProjectFile,
                       inherited: Dict[str, str]) -> Dict[str, str]:
    """Gives the variables of a run of a project, as an activation of
    its environment sets them: its folders of programs first on 'PATH',
    and 'CONDA_PREFIX' or 'VIRTUAL_ENV'; those inherited for a Python
    of the user's own."""
    made = dict(inherited)
    manager = project.getManager()
    if manager == 'interpreter' or cls.findInterpreter(project) is None:
      return made
    prefix = cls.findPrefix(project)
    if manager == 'venv':
      folders = [os.path.join(prefix, 'Scripts' if cls.isWindows()
                              else 'bin')]
      made['VIRTUAL_ENV'] = prefix
    elif cls.isWindows():
      folders = [prefix, os.path.join(prefix, 'Library', 'bin'),
                 os.path.join(prefix, 'Scripts')]
      made['CONDA_PREFIX'] = prefix
    else:
      folders = [os.path.join(prefix, 'bin')]
      made['CONDA_PREFIX'] = prefix
    path = made.get('PATH', '')
    made['PATH'] = os.pathsep.join(folders + ([path] if path else []))
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The programs of conda, the first found used.
  TOOLS = ('mamba', 'micromamba', 'conda')
  #  The folders, in the home folder, conda is usually installed in.
  BASES = ('miniforge3', 'mambaforge', 'micromamba', 'miniconda3',
           'anaconda3')
  #  Anaconda's own channels.
  ANACONDA = ('defaults', 'anaconda', 'main', 'r', 'msys2')
  RUNNER = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        '_setup_runner.py')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
