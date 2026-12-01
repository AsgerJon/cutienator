"""ProjectFile is what CutiePy knows of a project: its kind, the files and
folders marked for its roles, and its environment of Python."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING

from ._project_kind import ProjectKind

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional

  from ._project_role import ProjectRole


class ProjectFile:
  """
  What CutiePy knows of a project, kept in '.cutiepy/project.json' in
  its folder, which may go into git with it:

  - its kind, see 'ProjectKind': 'python' or 'plain';
  - the files and folders marked for its roles, each relative to the
    folder of the project; a role not marked is where 'ProjectRole'
    says it usually is;
  - how its environment of Python is made: 'conda' (with mamba or conda,
    from conda-forge, in '.conda'), 'venv' (Python's own, with pip, in
    '.venv') or 'interpreter' (a Python of the user's own, by its path);
    see 'EnvironmentManager'.

  'load' reads it, or, for a folder without one, guesses it from what
  is there: a project of Python where there is code of Python, the
  roles where their usual files are, and the environment there is.
  'save' writes it.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findPath(cls, root: str) -> str:
    """Gives where the project file of a folder is kept."""
    return os.path.join(root, cls.FOLDER, cls.NAME)

  @classmethod
  def load(cls, root: str) -> ProjectFile:
    """
    Gives the project of a folder: as its project file says, or guessed
    from what the folder holds where it has none.

    Raises
    ------

    ValueError
      The project file is not one CutiePy wrote.
    """
    project = cls(root)
    path = cls.findPath(project.getRoot())
    if not os.path.isfile(path):
      project.guess()
      return project
    try:
      with open(path, encoding='utf-8') as file:
        record = json.load(file)
    except ValueError as refusal:
      raise ValueError('%s is no JSON: %s' % (path, refusal))
    project.setRecord(record, path)
    return project

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FOLDER = '.cutiepy'
  NAME = 'project.json'
  MARK = 'cutiePyProject'
  MANAGERS = ('conda', 'venv', 'interpreter')
  #  The files that tell a folder holds a project of Python.
  PYTHON_SIGNS = ('pyproject.toml', 'setup.py', 'setup.cfg',
                  'requirements.txt', 'environment.yml')

  #  Fallback Variables

  #  Private Variables
  __project_root__ = None
  __project_kind__ = 'python'
  __project_roles__ = None
  __project_manager__ = 'conda'
  __project_interpreter__ = ''

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getRoot(self) -> str:
    """Gives the folder of the project."""
    return self.__project_root__

  def getKind(self) -> str:
    """Gives the kind of the project, as 'python'."""
    return self.__project_kind__

  def getRoles(self) -> List[ProjectRole]:
    """Gives the roles the kind of the project has."""
    return list(ProjectKind.findRoles(self.__project_kind__))

  def getMarks(self) -> Dict[str, str]:
    """Gives the paths marked for roles, by the keys of the roles, each
    relative to the folder of the project."""
    return dict(self.__project_roles__)

  def findRolePath(self, key: str) -> str:
    """
    Gives the path of a role: the one marked, else where the role
    usually is; it may not be there.

    Raises
    ------

    KeyError
      The kind of the project has no role of the key.
    """
    role = ProjectKind.findRole(self.__project_kind__, key)
    relative = self.__project_roles__.get(key, role.getPath())
    return os.path.normpath(os.path.join(self.__project_root__, relative))

  def findExisting(self, key: str) -> Optional[str]:
    """Gives the path of a role where it is there, as a file or a folder
    as the role is, else None."""
    role = ProjectKind.findRole(self.__project_kind__, key)
    path = self.findRolePath(key)
    there = os.path.isdir(path) if role.isFolder() else os.path.isfile(
        path)
    return path if there else None

  def findRoleAt(self, path: str) -> Optional[ProjectRole]:
    """Gives the role a file or a folder has in the project, or None."""
    path = os.path.normpath(os.path.abspath(path))
    for role in self.getRoles():
      if self.findRolePath(role.getKey()) == path:
        return role
    return None

  def findMissing(self) -> List[ProjectRole]:
    """Gives the roles the project needs and does not have."""
    return [role for role in self.getRoles() if role.isRequired()
            and self.findExisting(role.getKey()) is None]

  def getManager(self) -> str:
    """Gives how the environment of Python is made: 'conda', 'venv' or
    'interpreter'."""
    return self.__project_manager__

  def getInterpreter(self) -> str:
    """Gives the path of the Python of the user's own, for the manager
    'interpreter'; '' where none is set."""
    return self.__project_interpreter__

  def getRecord(self) -> Dict[str, Any]:
    """Gives the project as the project file keeps it."""
    return {self.MARK: 1, 'kind': self.__project_kind__,
            'roles': dict(sorted(self.__project_roles__.items())),
            'environment': {'manager': self.__project_manager__,
                            'interpreter': self.__project_interpreter__}}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setKind(self, kind: str) -> None:
    """
    Sets the kind of the project; marks of roles the kind lacks go.

    Raises
    ------

    KeyError
      There is no kind of the name.
    """
    keys = [role.getKey() for role in ProjectKind.findRoles(kind)]
    self.__project_kind__ = kind
    self.__project_roles__ = {key: path for key, path in
                              self.__project_roles__.items() if key in keys}

  def markRole(self, key: str, path: str) -> None:
    """
    Marks a file or a folder of the project for a role; a role has one
    path, so the one marked before is no longer it.

    Raises
    ------

    KeyError
      The kind of the project has no role of the key.
    ValueError
      The path is outside the folder of the project, or is a folder
      where the role is a file, or a file where it is a folder.
    """
    role = ProjectKind.findRole(self.__project_kind__, key)
    path = os.path.normpath(os.path.abspath(path))
    relative = os.path.relpath(path, self.__project_root__)
    if relative == os.pardir or relative.startswith(os.pardir + os.sep):
      raise ValueError("'%s' is outside the project." % path)
    if os.path.exists(path) and os.path.isdir(path) != role.isFolder():
      raise ValueError("%s is a %s, and '%s' is not." % (
          role.getLabel(), 'folder' if role.isFolder() else 'file', path))
    self.__project_roles__[key] = relative.replace(os.sep, '/')

  def clearRole(self, key: str) -> None:
    """Takes the mark of a role away: it is where it usually is again."""
    self.__project_roles__.pop(key, None)

  def setManager(self, manager: str) -> None:
    """
    Sets how the environment of Python is made.

    Raises
    ------

    ValueError
      It is none of 'conda', 'venv' and 'interpreter'.
    """
    if manager not in self.MANAGERS:
      raise ValueError("An environment is made by %s, not '%s'." % (
          ', '.join(self.MANAGERS), manager))
    self.__project_manager__ = manager

  def setInterpreter(self, path: str) -> None:
    """Sets the path of the Python of the user's own."""
    self.__project_interpreter__ = str(path)

  def setRecord(self, record: Any, where: str = 'The record') -> None:
    """
    Sets the project as a project file keeps it.

    Raises
    ------

    ValueError
      The record is not one CutiePy wrote.
    """
    if not isinstance(record, dict) or record.get(self.MARK) != 1:
      raise ValueError('%s is no project file of CutiePy.' % where)
    kind = record.get('kind')
    roles = record.get('roles', {})
    environment = record.get('environment', {})
    if kind not in ProjectKind.KINDS or not isinstance(
        roles, dict) or not isinstance(environment, dict):
      raise ValueError('%s holds a project of a form CutiePy does not '
                       'know.' % where)
    self.__project_kind__ = kind
    self.__project_roles__ = {}
    known = [role.getKey() for role in ProjectKind.findRoles(kind)]
    for key, path in roles.items():
      if key in known and isinstance(path, str):
        self.__project_roles__[key] = path
    self.setManager(environment.get('manager', 'conda'))
    self.setInterpreter(environment.get('interpreter', ''))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, root: str) -> None:
    """The project of a folder: of Python, nothing marked, its
    environment made by conda; see 'load' and 'guess'."""
    self.__project_root__ = os.path.normpath(os.path.abspath(root))
    self.__project_roles__ = {}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def guess(self) -> None:
    """Guesses the project from what its folder holds: Python where there
    is code of Python or a sign of it, else other; the environment there
    is, conda where there is none."""
    root = self.__project_root__
    names = os.listdir(root) if os.path.isdir(root) else []
    python = any(name in self.PYTHON_SIGNS or name.endswith('.py')
                 for name in names) or os.path.isdir(
        os.path.join(root, 'src'))
    self.setKind('python' if python else 'plain')
    self.__project_roles__ = {}
    if os.path.isdir(os.path.join(root, '.venv')) and not os.path.isdir(
        os.path.join(root, '.conda')):
      self.setManager('venv')
    else:
      self.setManager('conda')

  def save(self) -> None:
    """
    Writes the project file.

    Raises
    ------

    OSError
      It cannot be written.
    """
    path = self.findPath(self.__project_root__)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temporary = path + '.new'
    with open(temporary, 'w', encoding='utf-8') as file:
      json.dump(self.getRecord(), file, indent=2)
      file.write('\n')
    os.replace(temporary, path)
