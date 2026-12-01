"""ProjectRole is a part a project of CutiePy may have: a file or a folder
with a job, as its license or the folder of its sources."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations


class ProjectRole:
  """
  A part a project may have, a file or a folder with a job: the license,
  the readme, the folder of the sources. Its key names it in the project
  file, see 'ProjectFile'; its label and its words name it to the user;
  its path is where a project of CutiePy has it unless the user marks
  another; a required role missing is a problem of the project, as the
  license is. See 'ProjectKind' for the roles of each kind of project.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __role_key__ = None
  __role_label__ = None
  __role_folder__ = False
  __role_required__ = False
  __role_path__ = None
  __role_words__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getKey(self) -> str:
    """Gives the name of the role in the project file, as 'license'."""
    return self.__role_key__

  def getLabel(self) -> str:
    """Gives the name of the role shown to the user, as 'License'."""
    return self.__role_label__

  def isFolder(self) -> bool:
    """Tells whether the role is a folder, else a file."""
    return self.__role_folder__

  def isRequired(self) -> bool:
    """Tells whether every project needs the role."""
    return self.__role_required__

  def getPath(self) -> str:
    """Gives where a project has the role unless another is marked,
    relative to its folder, as 'LICENSE'."""
    return self.__role_path__

  def getWords(self) -> str:
    """Gives what the role is for, in a sentence."""
    return self.__role_words__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, key: str, label: str, path: str, words: str,
               folder: bool = False, required: bool = False) -> None:
    """A role of a key, label, usual path and words; a file unless
    'folder', needed only where 'required'."""
    self.__role_key__, self.__role_label__ = key, label
    self.__role_path__, self.__role_words__ = path, words
    self.__role_folder__, self.__role_required__ = folder, required

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PYTHON API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __repr__(self) -> str:
    """Gives the role as code that makes it."""
    return 'ProjectRole(%r, %r, %r, ...)' % (
        self.__role_key__, self.__role_label__, self.__role_path__)
