"""Sheet is what RainWork shows and saves: the lines, their parameters,
and the place of the plane in view."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import difflib
import math
import os
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ._entry import Entry
from ._formula_error import FormulaError
from ._parameter import Parameter
from ._plane_look import PlaneLook

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  Listener = Callable[[str], None]


class Sheet:
  """
  A sheet of RainWork: its lines, the parameters they use, and where
  the plane is in view, which is what a '.rain' file keeps.

  What it tells
  -------------

  Every change goes through a method of the sheet, which then tells the
  functions of 'addListener' what changed, by one of the words of
  'CHANGES':

  - 'rows': lines were added, removed, or the whole sheet replaced; the
    list of lines is made again.
  - 'lines': the text, color, showing or seeds of a line changed; the
    plane is drawn again and the notes under the lines follow.
  - 'values': values of parameters changed, as while playing.
  - 'ranges': which parameters there are, or their ranges, changed.
  - 'place': the place of the plane in view was set from outside, as
    by opening a file.
  - 'notes': why a plot could not be drawn changed; the notes under
    the lines follow.
  - 'syntax': the syntax the lines are read in changed.
  - 'look': an option of the look of the plane changed; see
    'PlaneLook'.

  Parameters
  ----------

  The parameters shown are those the lines use, in the order the lines
  first use them. A parameter a line no longer uses is kept aside, so
  typing a line anew gives it back its value and range.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  CHANGES = ('rows', 'lines', 'values', 'ranges', 'place', 'notes',
             'syntax', 'look')
  #  The colors new lines get, in turn.
  COLORS = ((112, 162, 240), (238, 98, 98), (136, 200, 120),
            (236, 162, 86), (178, 136, 232), (98, 198, 212),
            (230, 204, 110))
  #  The place of the plane a new sheet shows: the middle and the pixels
  #  of one unit.
  HOME = (0.0, 0.0, 60.0)
  UNTITLED = 'Untitled.rain'

  #  Fallback Variables

  #  Private Variables
  __sheet_entries__ = None
  #  Every parameter made, by name, and the names used, in order.
  __sheet_parameters__ = None
  __used_names__ = None
  __sheet_place__ = (0.0, 0.0, 60.0)
  __sheet_listeners__ = None
  __file_path__ = None
  __sheet_modified__ = False
  #  The syntax the lines are read in, see 'LineReader'.
  __sheet_syntax__ = 'python'
  #  The options of the look of the plane it sets, by key.
  __sheet_look__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEntries(self) -> List[Entry]:
    """Gives the lines, in order."""
    if self.__sheet_entries__ is None:
      self.__sheet_entries__ = []
    return self.__sheet_entries__

  def _getMade(self) -> Dict[str, Parameter]:
    """Gives every parameter made, by name."""
    if self.__sheet_parameters__ is None:
      self.__sheet_parameters__ = {}
    return self.__sheet_parameters__

  def getParameters(self) -> List[Parameter]:
    """Gives the parameters the lines use, in order."""
    made = self._getMade()
    return [made[name] for name in self.__used_names__ or ()]

  def getParameter(self, name: str) -> Parameter:
    """
    Gives the parameter of a name.

    Raises
    ------

    KeyError
      The lines use no parameter of that name.
    """
    if name not in (self.__used_names__ or ()):
      infoSpec = """The lines use no parameter '%s'."""
      raise KeyError(infoSpec % name)
    return self._getMade()[name]

  def getValues(self) -> Dict[str, float]:
    """Gives the value of each parameter the lines use, by name."""
    return {parameter.getName(): parameter.getValue()
            for parameter in self.getParameters()}

  def isPlaying(self) -> bool:
    """Tells whether a parameter plays."""
    return any(p.isPlaying() for p in self.getParameters())

  def getPlace(self) -> Tuple[float, float, float]:
    """Gives the middle of the plane in view and the pixels of a
    unit."""
    return self.__sheet_place__

  def getFilePath(self) -> Optional[str]:
    """Gives the file the sheet was opened from or saved to, or
    None."""
    return self.__file_path__

  def getTitle(self) -> str:
    """Gives the name of the file of the sheet, or 'UNTITLED'."""
    if self.__file_path__ is None:
      return self.UNTITLED
    return os.path.basename(self.__file_path__)

  def getLook(self) -> Dict[str, Any]:
    """Gives every option of the look of the plane: as the sheet sets
    it, or its default, which is another where the plane shows a
    picture of colors; see 'PlaneLook'."""
    return PlaneLook.fill(self.__sheet_look__ or {}, self.isPictured())

  def isPictured(self) -> bool:
    """Tells whether a line shown draws a picture of colors: a complex
    map or a fractal."""
    for entry in self.getEntries():
      plot = entry.getPlot()
      if entry.isShown() and plot is not None and (
          plot.getLegendMark() == 'colors'):
        return True
    return False

  def clearLook(self) -> None:
    """Drops every option of the look the sheet sets, so the plane
    looks as by default."""
    self.__sheet_look__ = {}
    self._change('look')

  def setLookValue(self, key: str, value: Any) -> None:
    """
    Sets an option of the look of the plane.

    Raises
    ------

    KeyError
      The plane has no option of that key.
    FormulaError
      The option does not allow the value.
    """
    checked = PlaneLook.findOption(key).check(value)
    if self.__sheet_look__ is None:
      self.__sheet_look__ = {}
    self.__sheet_look__[key] = checked
    self._change('look')

  def getSyntax(self) -> str:
    """Gives the syntax the lines are read in: 'python' or
    'mathematics'."""
    return self.__sheet_syntax__

  def isModified(self) -> bool:
    """Tells whether the sheet changed since it was opened or saved."""
    return self.__sheet_modified__

  def findSeedEntry(self, preferred: Optional[Entry]) -> Optional[Entry]:
    """Gives the line a click on the plane gives a seed: the line given,
    where it is a shown direction field, or else the first shown
    direction field; None where there is none."""
    candidates = [preferred] if preferred is not None else []
    candidates.extend(self.getEntries())
    for entry in candidates:
      plot = entry.getPlot()
      if entry.isShown() and plot is not None and plot.takesSeeds():
        return entry
    return None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setPlace(self, x: float, y: float, unit: float,
               tell: bool = False) -> None:
    """
    Sets the middle of the plane in view and the pixels of a unit. Only
    where 'tell' is true are the listeners told, as the canvas sets it
    itself while the user moves the plane.

    Raises
    ------

    ValueError
      A number is not finite, or the unit is not positive.
    """
    if not all(math.isfinite(v) for v in (x, y, unit)) or unit <= 0.0:
      infoSpec = """A place is finite, with a positive unit: %r."""
      raise ValueError(infoSpec % ((x, y, unit),))
    self.__sheet_place__ = (float(x), float(y), float(unit))
    if tell:
      self._tell('place')

  def setFilePath(self, path: Optional[str]) -> None:
    """Sets the file of the sheet."""
    self.__file_path__ = path

  def setModified(self, modified: bool) -> None:
    """Sets whether the sheet has changes not saved."""
    self.__sheet_modified__ = bool(modified)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def addListener(self, action: Listener) -> None:
    """Has a function told each change, by a word of 'CHANGES'."""
    if self.__sheet_listeners__ is None:
      self.__sheet_listeners__ = []
    self.__sheet_listeners__.append(action)

  def _tell(self, *changes: str) -> None:
    """Tells the listeners of changes."""
    for change in changes:
      for action in list(self.__sheet_listeners__ or ()):
        action(change)

  def _change(self, *changes: str) -> None:
    """Notes a change made by the user, and tells of it."""
    self.__sheet_modified__ = True
    self._tell(*changes)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __len__(self) -> int:
    """Gives the number of lines."""
    return len(self.getEntries())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self) -> None:
    """An empty sheet, showing 'HOME'."""
    self.__sheet_entries__ = []
    self.__sheet_parameters__ = {}
    self.__used_names__ = []
    self.__sheet_place__ = self.HOME

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _syncParameters(self) -> bool:
    """Makes the parameters the lines use, and gives whether which are
    used changed."""
    names = []
    for entry in self.getEntries():
      plot = entry.getPlot()
      if plot is None:
        continue
      for name in sorted(plot.getParameters()):
        if name not in names:
          names.append(name)
    made = self._getMade()
    for name in names:
      if name not in made:
        made[name] = Parameter(name)
    if names == self.__used_names__:
      return False
    for name in self.__used_names__ or ():
      if name not in names:
        made[name].setPlaying(False)
    self.__used_names__ = names
    return True

  def _checkEntry(self, entry: Entry) -> None:
    """
    Checks that a line is of the sheet.

    Raises
    ------

    TypeException
      It is not an 'Entry'.
    ValueError
      It is not of the sheet.
    """
    if not isinstance(entry, Entry):
      raise TypeException('entry', entry, Entry)
    if not any(entry is mine for mine in self.getEntries()):
      raise ValueError('The line %r is not of the sheet.' % entry)

  def addEntry(self, text: str = '',
               after: Optional[Entry] = None) -> Entry:
    """Adds a line of a text, after a line or at the end, in the next
    color."""
    entries = self.getEntries()
    color = self.COLORS[len(entries) % len(self.COLORS)]
    entry = Entry(text, color, self.getSyntax())
    if after is None:
      entries.append(entry)
    else:
      self._checkEntry(after)
      index = [id(e) for e in entries].index(id(after))
      entries.insert(index + 1, entry)
    ranges = self._syncParameters()
    self._change('rows', 'lines', *(('ranges',) if ranges else ()))
    return entry

  def _pickColor(self, taken: List[Entry]) -> Tuple[int, int, int]:
    """Gives the first color of 'COLORS' no line taken has, or the next
    in turn where all are taken."""
    used = {entry.getRgb() for entry in taken}
    for color in self.COLORS:
      if color not in used:
        return color
    return self.COLORS[len(taken) % len(self.COLORS)]

  def setLines(self, texts: List[str]) -> None:
    """
    Makes the lines of the sheet the texts given, one line a text, as
    the field of the lines holds them. A line whose text stayed is kept,
    with its color, look and seeds, where lines were added or removed
    around it; a line typed over keeps them too, its text read anew; a
    new line gets the first color free.
    """
    entries = self.getEntries()
    old = [entry.getText() for entry in entries]
    texts = [str(text) for text in texts]
    if texts == old:
      return
    made = []
    matcher = difflib.SequenceMatcher(a=old, b=texts, autojunk=False)
    for tag, first, last, start, stop in matcher.get_opcodes():
      if tag == 'equal':
        made.extend(entries[first:last])
        continue
      for step in range(stop - start):
        text = texts[start + step]
        if tag == 'replace' and first + step < last:
          entry = entries[first + step]
          entry.setText(text)
        else:
          entry = Entry(text, self._pickColor(made + entries),
                        self.getSyntax())
        made.append(entry)
    grown = [id(entry) for entry in made] != [id(e) for e in entries]
    self.__sheet_entries__ = made
    ranges = self._syncParameters()
    changes = (('rows',) if grown else ()) + ('lines',)
    self._change(*changes, *(('ranges',) if ranges else ()))

  def removeEntry(self, entry: Entry) -> None:
    """Removes a line."""
    self._checkEntry(entry)
    entries = self.getEntries()
    del entries[[id(e) for e in entries].index(id(entry))]
    ranges = self._syncParameters()
    self._change('rows', 'lines', *(('ranges',) if ranges else ()))

  def setEntryText(self, entry: Entry, text: str) -> None:
    """Sets the text of a line, and reads it."""
    self._checkEntry(entry)
    if text == entry.getText():
      return
    entry.setText(text)
    ranges = self._syncParameters()
    self._change('lines', *(('ranges',) if ranges else ()))

  def setEntryColor(self, entry: Entry, red: int, green: int,
                    blue: int) -> None:
    """Sets the color of a line."""
    self._checkEntry(entry)
    entry.setRgb(red, green, blue)
    self._change('lines')

  def setEntryStyle(self, entry: Entry, key: str, value: Any) -> None:
    """
    Sets an option of the look of a line.

    Raises
    ------

    KeyError
      The plot of the line has no option of that key.
    FormulaError
      The option does not allow the value.
    """
    self._checkEntry(entry)
    plot = entry.getPlot()
    options = {} if plot is None else {
        option.getKey(): option for option in plot.getStyleOptions()}
    if key not in options:
      infoSpec = """The line %r has no option '%s'."""
      raise KeyError(infoSpec % (entry.getText(), key))
    entry.setStyleValue(key, options[key].check(value))
    self._change('lines')

  def noteDrawError(self, entry: Entry, text: Optional[str]) -> None:
    """Notes why the plot of a line could not be drawn, or None where
    it could; tells of it where it changed."""
    if entry.getDrawError() != text:
      entry.setDrawError(text)
      self._tell('notes')

  def setSyntax(self, syntax: str) -> None:
    """
    Sets the syntax the lines are read in, and reads them all anew.

    Raises
    ------

    ValueError
      The syntax is none of 'LineReader.SYNTAXES'.
    """
    if syntax == self.__sheet_syntax__:
      return
    for entry in self.getEntries():
      entry.setSyntax(syntax)
    self.__sheet_syntax__ = syntax
    ranges = self._syncParameters()
    self._change('syntax', 'lines', *(('ranges',) if ranges else ()))

  def setEntryShown(self, entry: Entry, shown: bool) -> None:
    """Sets whether a line is drawn."""
    self._checkEntry(entry)
    entry.setShown(shown)
    self._change('lines')

  def addSeed(self, entry: Entry, x: float, y: float) -> None:
    """Adds a seed of a solution curve to a line."""
    self._checkEntry(entry)
    entry.addSeed(x, y)
    self._change('lines')

  def clearSeeds(self) -> None:
    """Drops the seeds of every line."""
    for entry in self.getEntries():
      entry.clearSeeds()
    self._change('lines')

  def setValue(self, name: str, value: float) -> None:
    """Sets the value of a parameter."""
    parameter = self.getParameter(name)
    before = (parameter.getLow(), parameter.getHigh())
    parameter.setValue(value)
    grew = before != (parameter.getLow(), parameter.getHigh())
    self._change('values', *(('ranges',) if grew else ()))

  def setRange(self, name: str, low: float, high: float) -> None:
    """Sets the range of a parameter."""
    self.getParameter(name).setRange(low, high)
    self._change('ranges', 'values')

  def setPeriod(self, name: str, seconds: float) -> None:
    """Sets the seconds a sweep of a parameter takes."""
    self.getParameter(name).setPeriod(seconds)
    self._change('ranges')

  def setBouncing(self, name: str, bounce: bool) -> None:
    """Sets whether a parameter turns at the ends."""
    self.getParameter(name).setBouncing(bounce)
    self._change('ranges')

  def setPlaying(self, name: str, playing: bool) -> None:
    """Sets whether a parameter plays; playing changes nothing to
    save."""
    self.getParameter(name).setPlaying(playing)
    self._tell('ranges')

  def setAllPlaying(self, playing: bool) -> None:
    """Plays every parameter, or stops every one."""
    for parameter in self.getParameters():
      parameter.setPlaying(playing)
    self._tell('ranges')

  def step(self, seconds: float) -> bool:
    """Plays the parameters that play on for a time, and gives whether
    any did."""
    playing = [p for p in self.getParameters() if p.isPlaying()]
    for parameter in playing:
      parameter.step(seconds)
    if playing:
      self._tell('values')
    return bool(playing)

  def toData(self) -> Dict[str, Any]:
    """Gives the sheet as a '.rain' file keeps it."""
    x, y, unit = self.getPlace()
    return {'syntax': self.getSyntax(),
            'look': dict(self.__sheet_look__ or {}),
            'lines': [entry.toData() for entry in self.getEntries()],
            'parameters': [p.toData() for p in self.getParameters()],
            'view': {'x': x, 'y': y, 'unit': unit}}

  def load(self, data: Dict[str, Any], path: Optional[str]) -> None:
    """
    Replaces the whole sheet by one 'toData' gave, and its file.

    Raises
    ------

    KeyError, ValueError, TypeError
      The data is not as 'toData' gives it.
    """
    syntax = str(data.get('syntax', 'python'))
    look = dict(data.get('look', {}))
    try:
      PlaneLook.fill(look)
    except (FormulaError, KeyError) as error:
      raise ValueError(str(error)) from None
    entries = [Entry.fromData(line, syntax)
               for line in data.get('lines', ())]
    made = {}
    for item in data.get('parameters', ()):
      parameter = Parameter.fromData(item)
      made[parameter.getName()] = parameter
    view = data.get('view', {})
    place = (float(view.get('x', self.HOME[0])),
             float(view.get('y', self.HOME[1])),
             float(view.get('unit', self.HOME[2])))
    self.__sheet_syntax__ = syntax
    self.__sheet_look__ = look
    self.__sheet_entries__ = entries
    self.__sheet_parameters__ = made
    self.__used_names__ = []
    self._syncParameters()
    self.setPlace(*place)
    self.__file_path__ = path
    self.__sheet_modified__ = False
    self._tell(*self.CHANGES)

  def clear(self) -> None:
    """Replaces the sheet by an empty one of one empty line."""
    self.load({'lines': [{'text': ''}]}, None)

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
