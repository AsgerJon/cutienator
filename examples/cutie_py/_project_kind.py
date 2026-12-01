"""ProjectKind names the kinds of project CutiePy knows, and the roles of
the files and folders of each."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ._project_role import ProjectRole

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple


class ProjectKind:
  """
  The kinds of project CutiePy knows, and the roles of the files and
  folders of each, see 'ProjectRole'. Every project has the roles of
  'COMMON': the license, which it needs, the readme, the guide for
  contributors and what git ignores. A project of Python has those of
  'PYTHON' too: the folders of its sources and its tests, its
  'pyproject.toml', the environment of conda it needs and the
  requirements of pip.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def getNames(cls) -> List[str]:
    """Gives the names of the kinds, as 'python'."""
    return list(cls.KINDS)

  @classmethod
  def getLabel(cls, kind: str) -> str:
    """
    Gives the name of a kind shown to the user, as 'Python'.

    Raises
    ------

    KeyError
      There is no kind of the name.
    """
    return cls.KINDS[kind][0]

  @classmethod
  def findRoles(cls, kind: str) -> Tuple[ProjectRole, ...]:
    """
    Gives the roles of a kind of project, those of every project first.

    Raises
    ------

    KeyError
      There is no kind of the name.
    """
    return cls.KINDS[kind][1]

  @classmethod
  def findRole(cls, kind: str, key: str) -> ProjectRole:
    """
    Gives a role of a kind of project by its key.

    Raises
    ------

    KeyError
      The kind has no role of the key, or there is no kind of the name.
    """
    for role in cls.findRoles(kind):
      if role.getKey() == key:
        return role
    raise KeyError("A project of %s has no role '%s'." % (
        cls.getLabel(kind), key))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  COMMON = (
      ProjectRole('license', 'License', 'LICENSE',
                  'The terms under which others may use the project; '
                  'every project needs one.', required=True),
      ProjectRole('readme', 'Readme', 'README.md',
                  'What the project is, and how to install and use it.'),
      ProjectRole('contributing', 'Guide for contributors',
                  'CONTRIBUTING.md',
                  'How others report problems and offer changes.'),
      ProjectRole('gitignore', 'Ignored by git', '.gitignore',
                  'The files git leaves out of the repository.'),
  )
  PYTHON = (
      ProjectRole('sources', 'Sources', 'src',
                  'The packages of the project; first on the path of '
                  'imports when it runs.', folder=True),
      ProjectRole('tests', 'Tests', 'tests',
                  'The tests of the project.', folder=True),
      ProjectRole('pyproject', 'Project configuration', 'pyproject.toml',
                  "The project's name, version and how it is built "
                  "(PEP 621)."),
      ProjectRole('condaEnvironment', 'Environment of conda',
                  'environment.yml',
                  'The packages of conda the project needs: the '
                  'environment CutiePy makes, from conda-forge.'),
      ProjectRole('pipRequirements', 'Requirements of pip',
                  'requirements.txt',
                  'The packages of pip the project needs: installed into '
                  'a virtual environment, or after conda.'),
  )
  KINDS = {
      'python': ('Python', COMMON + PYTHON),
      'plain': ('Other', COMMON),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
