"""History keeps the steps of an example program of cutienator that
can be undone and redone."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  #  A step: what it is called, as 'Paintbrush', and the work as it
  #  was before it, as 'Document.takeSnapshot' gave it.
  Step = Tuple[str, Any]


class History:
  """
  The steps that can be undone and redone. Each step holds the whole
  work as it was before the step, as a picture or a timeline, so
  undoing puts that back, and holds the work as it was before undoing
  for redoing it. At most
  'STEP_LIMIT' steps are kept; the oldest goes first.

  It knows nothing of the work: the program hands it what to keep, and
  gets it back.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  STEP_LIMIT = 40

  #  Fallback Variables

  #  Private Variables
  __undo_steps__ = None
  __redo_steps__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _getUndoSteps(self) -> List[Step]:
    """Gives the steps that can be undone, the latest last."""
    if self.__undo_steps__ is None:
      self.__undo_steps__ = []
    return self.__undo_steps__

  def _getRedoSteps(self) -> List[Step]:
    """Gives the steps that can be redone, the next last."""
    if self.__redo_steps__ is None:
      self.__redo_steps__ = []
    return self.__redo_steps__

  def getUndoName(self) -> Optional[str]:
    """Gives the name of the step 'undo' would undo, or None when there
    is none."""
    steps = self._getUndoSteps()
    return steps[-1][0] if steps else None

  def getRedoName(self) -> Optional[str]:
    """Gives the name of the step 'redo' would redo, or None when there
    is none."""
    steps = self._getRedoSteps()
    return steps[-1][0] if steps else None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __str__(self) -> str:
    """Says how many steps can be undone and redone."""
    infoSpec = """<History: %d to undo, %d to redo>"""
    undo, redo = self._getUndoSteps(), self._getRedoSteps()
    return infoSpec % (len(undo), len(redo))

  __repr__ = __str__

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def record(self, name: str, before: Any) -> None:
    """Keeps a step about to be taken, with the work as it is before
    it. What could be redone is forgotten, as in every program."""
    steps = self._getUndoSteps()
    steps.append((name, before))
    del steps[:-self.STEP_LIMIT]
    self._getRedoSteps().clear()

  def undo(self, present: Any) -> Optional[Step]:
    """Takes the latest step back: gives its name and the work as it
    was before it, and keeps the present one for 'redo'. Gives None when
    there is nothing to undo."""
    steps = self._getUndoSteps()
    if not steps:
      return None
    name, before = steps.pop()
    self._getRedoSteps().append((name, present))
    return name, before

  def redo(self, present: Any) -> Optional[Step]:
    """Takes the step 'undo' took back once more: gives its name and the
    work as it was after it. Gives None when there is nothing to
    redo."""
    steps = self._getRedoSteps()
    if not steps:
      return None
    name, after = steps.pop()
    self._getUndoSteps().append((name, present))
    return name, after

  def clear(self) -> None:
    """Forgets every step, as when other work is opened."""
    self._getUndoSteps().clear()
    self._getRedoSteps().clear()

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
