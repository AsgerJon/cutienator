"""SaveActions are what Cute IDE does to a file when the user saves it:
the actions on save the settings ask for."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import getpass
import os
from typing import TYPE_CHECKING

from ._code_analysis import CodeAnalysis
from ._code_formatter import CodeFormatter
from ._copyright_notice import CopyrightNotice
from ._git_changes import GitChanges
from ._import_cleaner import ImportCleaner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Optional, Tuple

  from ._ide_settings import IdeSettings

  Edit = Tuple[int, int, Optional[List[str]]]


class SaveActions:
  """
  The actions on save of an 'IdeSettings', run on the text of a file
  before it is written, in this order, each only when the settings ask
  for it and, but the last two, only on a file of Python:

  1. The imports never used are taken out, as by 'ImportCleaner'.
  2. The notice of copyright and license is put in, or its year brought
     up to date, by 'CopyrightNotice'; '$author' is the name git knows
     the user by, else the name of the user of the system.
  3. The code is reformatted to the style, by 'CodeFormatter'.
  4. The spaces at the ends of lines are taken away, never inside a
     string of Python.
  5. The file ends with one line break.

  An action that cannot be done, as a reformat of a file Python does not
  take, is left out, and says why; the rest are done.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def applyLineEdits(text: str, edits: List[Edit]) -> str:
    """Gives a text with edits of whole lines made, from the last line
    up: each the first and last line, from 1, and the lines in their
    place, or None where they go."""
    lines = text.split('\n')
    for first, last, replaced in sorted(edits, key=lambda edit: -edit[0]):
      lines[first - 1:last] = [] if replaced is None else list(replaced)
    return '\n'.join(lines)

  @staticmethod
  def findAuthor(path: str) -> str:
    """Gives the name git knows the user by, in the folder of a file,
    else the name of the user of the system."""
    folder = os.path.dirname(os.path.abspath(path))
    name = GitChanges.runGit(folder, 'config', 'user.name') if (
        os.path.isdir(folder)) else None
    if name and name.strip():
      return name.strip()
    try:
      return getpass.getuser()
    except (KeyError, OSError):
      return 'unknown'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  NAMES = ('importsOnSave', 'noticeOnSave', 'reformatOnSave',
           'stripSpacesOnSave', 'newlineOnSave')

  #  Fallback Variables

  #  Private Variables
  __actions_settings__ = None
  __actions_author__ = None
  __actions_year__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isWanted(self) -> bool:
    """Tells whether the settings ask for any action on save."""
    return any(self.__actions_settings__.get(name) for name in self.NAMES)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, settings: IdeSettings, author: str, year: int) -> None:
    """The actions of settings, for an author and a year."""
    self.__actions_settings__ = settings
    self.__actions_author__ = author
    self.__actions_year__ = int(year)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def apply(self, text: str, path: str, python: bool
            ) -> Tuple[str, List[str], List[str]]:
    """Gives the text of a file at a path after its actions on save,
    what was done, and why an action was left out; see the class."""
    settings = self.__actions_settings__
    done, refused = [], []
    if python and settings.get('importsOnSave'):
      analysis = CodeAnalysis.analyze(text, path)
      if analysis.isParsed():
        edits = ImportCleaner.createEdits(text, analysis)
        if edits:
          text = self.applyLineEdits(text, edits)
          done.append('took out the imports never used')
      else:
        refused.append('Imports not cleaned: Python does not take the '
                       'file as it is.')
    if python and settings.get('noticeOnSave'):
      notice = CopyrightNotice(settings.get('noticeText'),
                               self.__actions_author__,
                               self.__actions_year__,
                               settings.get('noticeAtTop'))
      changed = notice.apply(text, os.path.basename(path))
      if changed != text:
        text = changed
        done.append('put in the notice')
    if python and settings.get('reformatOnSave'):
      try:
        changed = CodeFormatter(settings).reformat(text)
      except (ValueError, RuntimeError) as refusal:
        refused.append('Not reformatted: %s' % refusal)
      else:
        if changed != text:
          text = changed
          done.append('reformatted')
    if settings.get('stripSpacesOnSave'):
      if python:
        changed = CodeFormatter.stripTrailingSpaces(text)
      else:
        changed = '\n'.join(line.rstrip() for line in text.split('\n'))
      if changed != text:
        text = changed
        done.append('took away spaces at the ends of lines')
    if settings.get('newlineOnSave') and text.strip():
      changed = text.rstrip('\n') + '\n'
      if changed != text:
        text = changed
        done.append('ended it with one line break')
    return text, done, refused
