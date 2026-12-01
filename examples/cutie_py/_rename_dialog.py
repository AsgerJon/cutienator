"""RenameDialog shows the places a rename across a project would change,
each to keep or leave."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import keyword
import os
from typing import TYPE_CHECKING

from cutienator.QtWidgets import QDialog, QHBoxLayout, QLabel, QLineEdit
from cutienator.QtWidgets import QVBoxLayout

from ..cute_kit import Button, Row, RowList
from ._code_style import CodeStyle

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional

  from cutienator.QtWidgets import QWidget

  Place = Dict[str, Any]


class RenameDialog(QDialog):
  """
  A rename of a name across the project: the new name, and every place
  of the old one, see 'ProjectRename.findPlaces', a row each under the
  file it is in, with a check box: those checked are changed. A click
  on a box, or Space, turns it; on the row of a file, every place of
  the file. Choosing a place shows it, by the function of places.

  'Rename' accepts where the new name is a name of Python and no
  keyword; 'getNewName' and 'getChosen' give what to do. The window
  does the renaming.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables
  __old_name__ = None
  __rename_places__ = None
  __rename_root__ = None
  __name_field__ = None
  __place_list__ = None
  __rename_note__ = None
  __place_action__ = None
  #  Python holds the buttons, whose overrides die with the cute objects.
  __dialog_buttons__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getNewName(self) -> str:
    """Gives the new name typed."""
    return self.__name_field__.text().strip()

  def getPlaces(self) -> List[Place]:
    """Gives every place, each with whether it is checked."""
    return [dict(place) for place in self.__rename_places__]

  def getChosen(self) -> List[Place]:
    """Gives the places checked."""
    return [dict(place) for place in self.__rename_places__
            if place['checked']]

  def getPlaceList(self) -> RowList:
    """Gives the list of the places."""
    return self.__place_list__

  def getNote(self) -> str:
    """Gives what the dialog says of the rename."""
    return self.__rename_note__.text()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setNewName(self, name: str) -> None:
    """Puts a new name in its field."""
    self.__name_field__.setText(name)
    self._showNote()

  def setPlaceAction(self, action: Callable[[str, int, int], None]
                     ) -> None:
    """Sets what shows a place, by its path, line and column."""
    self.__place_action__ = action

  def toggleFile(self, path: str) -> None:
    """Checks every place of a file, or none where all are checked."""
    places = [p for p in self.__rename_places__ if p['path'] == path]
    now = not all(place['checked'] for place in places)
    for place in places:
      place['checked'] = now
    self._showPlaces()

  def togglePlace(self, index: int) -> None:
    """Checks a place by its index among all, or takes its check off."""
    place = self.__rename_places__[index]
    place['checked'] = not place['checked']
    self._showPlaces()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _toggle(self, row: Row) -> None:
    """A check box was clicked: of a file, or of a place."""
    kind, value = row.getPayload()
    if kind == 'file':
      self.toggleFile(value)
    else:
      self.togglePlace(value)

  def _show(self, row: Row) -> None:
    """A place was chosen: it is shown."""
    kind, value = row.getPayload()
    if kind == 'place' and self.__place_action__ is not None:
      place = self.__rename_places__[value]
      self.__place_action__(place['path'], place['line'], place['column'])

  def _rename(self) -> None:
    """'Rename' was clicked: accepted where the new name may be one."""
    if self.isNameAllowed():
      self.accept()
    else:
      self._showNote()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, old: str, places: List[Place], root: str,
               parent: Optional[QWidget] = None) -> None:
    """The dialog of a rename of a name, its places, and the folder the
    paths are shown from."""
    super().__init__(parent)
    self.setWindowTitle("Rename '%s'" % old)
    self.resize(760, 520)
    self.__old_name__ = old
    self.__rename_places__ = [dict(place) for place in places]
    self.__rename_root__ = root
    field = QLineEdit(old)
    field.setFont(CodeStyle.getFont())
    field.textChanged.connect(lambda *_: self._showNote())
    listed = RowList()
    listed.setEmptyText("No place of '%s' is found." % old)
    listed.setCheckAction(self._toggle)
    listed.setChooseAction(self._show)
    note = QLabel('')
    note.setWordWrap(True)
    buttons = []
    row = QHBoxLayout()
    row.addStretch(1)
    for text, action in (('Rename', self._rename), ('Cancel', self.reject)):
      button = Button(text)
      button.setAction(action)
      buttons.append(button)
      row.addWidget(button)
    rows = QVBoxLayout(self)
    rows.addWidget(QLabel("New name of '%s':" % old))
    rows.addWidget(field)
    rows.addWidget(listed, 1)
    rows.addWidget(note)
    rows.addLayout(row)
    self.__name_field__, self.__place_list__ = field, listed
    self.__rename_note__ = note
    self.__dialog_buttons__ = buttons
    self._showPlaces()
    self._showNote()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _showPlaces(self) -> None:
    """Shows the places under their files, as they are checked."""
    rows, files = [], {}
    for index, place in enumerate(self.__rename_places__):
      files.setdefault(place['path'], []).append(index)
    for path, indexes in files.items():
      checked = [self.__rename_places__[i]['checked'] for i in indexes]
      check = True if all(checked) else ('partial' if any(checked) else (
          False))
      shown = os.path.relpath(path, self.__rename_root__) if (
          self.__rename_root__) else path
      rows.append(Row(shown, '%d of %d' % (sum(checked), len(checked)),
                      ('F', 'cyan'), ('file', path), bold=True,
                      check=check))
      for index in indexes:
        place = self.__rename_places__[index]
        rows.append(Row(place['text'].strip(), 'line %d' % place['line'],
                        None, ('place', index), indent=1,
                        check=place['checked']))
    self.__place_list__.setRows(rows, keep=True)
    self._showNote()

  def isNameAllowed(self) -> bool:
    """Tells whether the new name is a name of Python, no keyword, and
    not the old one."""
    name = self.getNewName()
    return name.isidentifier() and not keyword.iskeyword(name) and (
        name != self.__old_name__)

  def _showNote(self) -> None:
    """Says how many places change, or why the new name may not be."""
    name = self.getNewName()
    if self.__rename_note__ is None:
      return
    if not self.isNameAllowed():
      self.__rename_note__.setText("'%s' is no new name of Python." % name)
      return
    chosen = self.getChosen()
    files = len({place['path'] for place in chosen})
    self.__rename_note__.setText(
        '%d places in %d files change; %d are left as they are.' % (
            len(chosen), files, len(self.__rename_places__) - len(chosen)))
