"""FormerName moves what CutiePy kept under its former name, Cute IDE,
to the folders of its own name."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import os
from typing import TYPE_CHECKING

from ._managed_install import ManagedInstall
from ._session import Session

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import List, Tuple


class FormerName:
  """
  Moves what CutiePy kept under its former name, Cute IDE, to the
  folders of its own name, once, as it starts: the folder 'cute_ide'
  among the settings of the user (the session, the memory of the AI
  completion, the schemes of colors, the id of the session of Wayland)
  and the folder 'cute_ide' among the caches (llama.cpp's server and the
  models downloaded, so that none is downloaded again).

  A folder is moved only where the one of the new name is not there
  yet; where both are, the new one is used and the former left as it
  is. A move refused by the system raises.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findMoves(cls) -> List[Tuple[str, str]]:
    """Gives each folder of the former name with the folder of the new
    name it goes to: the settings, then the caches."""
    settings = os.path.dirname(Session.getDefaultPath())
    caches = os.path.dirname(ManagedInstall.findFolder())
    return [(os.path.join(os.path.dirname(folder), cls.FORMER), folder)
            for folder in (settings, caches)]

  @classmethod
  def moveFolders(cls) -> List[Tuple[str, str]]:
    """
    Moves each folder of the former name there is to the new name,
    where that is not there yet; gives the moves made.

    Raises
    ------

    OSError
      The system refused a move.
    """
    made = []
    for former, folder in cls.findMoves():
      if os.path.isdir(former) and not os.path.exists(folder):
        os.replace(former, folder)
        made.append((former, folder))
    return made

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The name of the folders CutiePy kept its things in as Cute IDE.
  FORMER = 'cute_ide'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables
