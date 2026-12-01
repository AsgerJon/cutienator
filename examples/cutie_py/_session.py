"""Session is what CutiePy remembers from one run to the next."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import copy
import json
import os
import tempfile
from typing import TYPE_CHECKING

from ._ide_settings import IdeSettings
from ._run_config import RunConfig

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple


class Session:
  """
  What CutiePy remembers from one run to the next, in a file of JSON
  in the folder of settings of the user, 'cutie_py/session.json': the
  folder open, the files open in it and where the cursor was in each,
  the file shown, the folders and the files opened before, the size of
  the font, the breakpoints and bookmarks of each file, the condition
  and the message to log of each breakpoint that has them, the
  expressions the debugger watches, and the settings, an
  'IdeSettings'. A file that is not one CutiePy wrote raises, so
  nothing of the user's is written over.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def getDefaultPath() -> str:
    """Gives where the session is kept: under '$XDG_CONFIG_HOME', or
    '~/.config'."""
    base = os.environ.get('XDG_CONFIG_HOME') or os.path.expanduser(
        '~/.config')
    return os.path.join(base, 'cutie_py', 'session.json')

  @classmethod
  def load(cls, path: Optional[str] = None) -> Session:
    """
    Gives the session kept at a path, an empty one when there is none.

    Raises
    ------

    ValueError
      The file is not a session CutiePy wrote.
    """
    path = cls.getDefaultPath() if path is None else path
    session = cls(path)
    if not os.path.exists(path):
      return session
    with open(path, encoding='utf-8') as file:
      text = file.read()
    try:
      record = json.loads(text)
    except ValueError as refusal:
      raise ValueError(cls._describeRefusal(path, str(refusal)))
    if not isinstance(record, dict) or record.get('format') != cls.FORMAT:
      raise ValueError(cls._describeRefusal(path, 'not a session'))
    if record.get('version', 0) > cls.VERSION:
      raise ValueError(cls._describeRefusal(path, 'a newer version'))
    session.__session_folder__ = record.get('folder')
    session.__session_files__ = [
        (str(p), int(n)) for p, n in record.get('files', ())]
    session.__session_current__ = record.get('current')
    try:
      session.setLayout(record.get('layout'))
      session.setSplit(record.get('split'))
    except ValueError as refusal:
      raise ValueError(cls._describeRefusal(path, str(refusal)))
    session.__recent_folders__ = list(record.get('recentFolders', ()))
    session.__recent_files__ = list(record.get('recentFiles', ()))
    session.__font_size__ = float(record.get('fontSize', cls.FONT_SIZE))
    session.__session_breakpoints__ = cls._readLines(
        record.get('breakpoints', {}))
    session.__session_bookmarks__ = cls._readLines(
        record.get('bookmarks', {}))
    session.setBreakpointSettings(record.get('breakpointSettings', {}))
    session.setWatches(record.get('watches', ()))
    try:
      session.__session_settings__ = IdeSettings.fromRecord(
          record.get('settings', {}))
      session.setRunConfigs([
          RunConfig.fromRecord(one) for one in record.get('runConfigs', ())])
    except ValueError as refusal:
      raise ValueError(cls._describeRefusal(path, str(refusal)))
    return session

  @staticmethod
  def _readLines(record: Dict[str, List[int]]) -> Dict[str, List[int]]:
    """Gives the lines marked in each file, as the session has them."""
    return {str(path): sorted({int(line) for line in lines})
            for path, lines in dict(record).items() if lines}

  @staticmethod
  def _describeRefusal(path: str, why: str) -> str:
    """Says why a file is not taken as a session."""
    infoSpec = """The file '%s' is not a session of CutiePy (%s). Move it
    away to begin afresh."""
    return ' '.join((infoSpec % (path, why)).split())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  FORMAT = 'cute-ide-session'
  VERSION = 1
  FONT_SIZE = 10.5
  KEPT = 12

  #  Fallback Variables

  #  Private Variables
  __session_path__ = None
  __session_folder__ = None
  __session_files__ = None
  __session_current__ = None
  #  How the editors were split, as 'EditorTabs.getRecord' gives it, or
  #  None when they were not.
  __session_split__ = None
  #  The panels of the window as Qt saves them, where each is, its size
  #  and whether it is shown, and the window's own size and place, each
  #  as base64 text; None before the window was first closed.
  __session_layout__ = None
  __recent_folders__ = None
  __recent_files__ = None
  __font_size__ = None
  __session_breakpoints__ = None
  __session_bookmarks__ = None
  __breakpoint_settings__ = None
  __session_watches__ = None
  __run_configs__ = None
  __session_settings__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getPath(self) -> str:
    """Gives where the session is kept."""
    return self.__session_path__

  def getFolder(self) -> Optional[str]:
    """Gives the folder open, or None."""
    return self.__session_folder__

  def getFiles(self) -> List[Tuple[str, int]]:
    """Gives the files open, each with where its cursor was."""
    return list(self.__session_files__ or ())

  def getLayout(self) -> Optional[Dict[str, str]]:
    """Gives the panels and the window as Qt saved them, 'state' and
    'geometry', each as base64 text, or None."""
    held = self.__session_layout__
    return None if held is None else dict(held)

  def getSplit(self) -> Optional[Dict[str, Any]]:
    """Gives how the editors were split, or None when they were not; see
    'EditorTabs.getRecord'."""
    return copy.deepcopy(self.__session_split__)

  def getCurrent(self) -> Optional[str]:
    """Gives the file shown, or None."""
    return self.__session_current__

  def getRecentFolders(self) -> List[str]:
    """Gives the folders opened before, the last first."""
    return list(self.__recent_folders__ or ())

  def getRecentFiles(self) -> List[str]:
    """Gives the files opened before, the last first."""
    return list(self.__recent_files__ or ())

  def getFontSize(self) -> float:
    """Gives the size of the font of the code, in points."""
    return self.__font_size__ or self.FONT_SIZE

  def getBreakpoints(self) -> Dict[str, List[int]]:
    """Gives the lines of the breakpoints of each file, from 1."""
    return {path: list(lines) for path, lines in (
        self.__session_breakpoints__ or {}).items()}

  def getSettings(self) -> IdeSettings:
    """Gives the settings the user chose."""
    if self.__session_settings__ is None:
      self.__session_settings__ = IdeSettings()
    return self.__session_settings__

  def getRunConfigs(self) -> List[RunConfig]:
    """Gives the run configurations kept, in their order."""
    return list(self.__run_configs__ or ())

  def getBreakpointSettings(self) -> Dict[str, Dict[int, Dict[str, str]]]:
    """Gives the condition and the message to log of each breakpoint
    that has them, by file and line from 1; see
    'CodeEditor.getBreakpointSettings'."""
    return {path: {line: dict(setting) for line, setting in lines.items()}
            for path, lines in (self.__breakpoint_settings__ or {}).items()}

  def getWatches(self) -> List[str]:
    """Gives the expressions the debugger watches, in order."""
    return list(self.__session_watches__ or ())

  def getBookmarks(self) -> Dict[str, List[int]]:
    """Gives the lines of the bookmarks of each file, from 1."""
    return {path: list(lines) for path, lines in (
        self.__session_bookmarks__ or {}).items()}

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setFolder(self, folder: Optional[str]) -> None:
    """Sets the folder open, and notes it among the recent ones."""
    self.__session_folder__ = folder
    if folder is not None:
      self.__recent_folders__ = self._putFirst(self.getRecentFolders(),
                                               folder)

  def setFiles(self, files: List[Tuple[str, int]],
               current: Optional[str]) -> None:
    """Sets the files open, where their cursors are, and the one
    shown."""
    self.__session_files__ = list(files)
    self.__session_current__ = current

  def setLayout(self, record: Optional[Dict[str, str]]) -> None:
    """
    Sets the panels and the window as Qt saved them, 'state' and
    'geometry', each as base64 text, or None.

    Raises
    ------

    ValueError
      The record is not of that form.
    """
    if record is None:
      self.__session_layout__ = None
      return
    if not isinstance(record, dict) or set(record) != {
        'state', 'geometry'} or not all(
        isinstance(value, str) for value in record.values()):
      raise ValueError('a layout of the window that is not one')
    self.__session_layout__ = dict(record)

  def setSplit(self, record: Optional[Dict[str, Any]]) -> None:
    """
    Sets how the editors are split, or None when they are not; see
    'EditorTabs.getRecord'.

    Raises
    ------

    ValueError
      The record is not of that form.
    """
    if record is None:
      self.__session_split__ = None
      return
    if not isinstance(record, dict) or record.get('orientation') not in (
        'right', 'down') or not isinstance(record.get('active'), int):
      raise ValueError('a split of the editors that is not one')
    groups = []
    for group in record.get('groups', ()):
      current = group.get('current')
      if current is not None and not isinstance(current, str):
        raise ValueError('a split of the editors that is not one')
      groups.append({'files': [[str(p), int(n)] for p, n in group.get(
          'files', ())], 'current': current})
    self.__session_split__ = {'orientation': record['orientation'],
                              'groups': groups,
                              'active': record['active']}

  def removeRecentFolder(self, folder: str) -> None:
    """Takes a folder off the folders opened before; the folder itself
    stays as it is."""
    self.__recent_folders__ = [one for one in self.getRecentFolders()
                               if one != folder]

  def noteFile(self, path: str) -> None:
    """Notes a file opened, among the recent ones."""
    self.__recent_files__ = self._putFirst(self.getRecentFiles(), path)

  def setFontSize(self, size: float) -> None:
    """Sets the size of the font of the code."""
    self.__font_size__ = float(size)

  def setBreakpoints(self, marks: Dict[str, List[int]]) -> None:
    """Sets the lines of the breakpoints of each file, from 1."""
    self.__session_breakpoints__ = self._readLines(marks)

  def setSettings(self, settings: IdeSettings) -> None:
    """Sets the settings the user chose."""
    self.__session_settings__ = settings

  def setBreakpointSettings(self, settings: Dict[str, Dict[Any, Any]]
                            ) -> None:
    """Sets the condition and the message to log of the breakpoints, by
    file and line from 1; those empty are left out."""
    kept = {}
    for path, lines in dict(settings).items():
      for line, setting in dict(lines).items():
        clean = {key: str(value) for key, value in dict(setting).items()
                 if key in ('condition', 'log') and str(value).strip()}
        if clean:
          kept.setdefault(str(path), {})[int(line)] = clean
    self.__breakpoint_settings__ = kept

  def setWatches(self, watches: List[str]) -> None:
    """Sets the expressions the debugger watches, in order."""
    self.__session_watches__ = [str(text) for text in watches if str(
        text).strip()]

  def setBookmarks(self, marks: Dict[str, List[int]]) -> None:
    """Sets the lines of the bookmarks of each file, from 1."""
    self.__session_bookmarks__ = self._readLines(marks)

  def setRunConfigs(self, configs: List[RunConfig]) -> None:
    """
    Sets the run configurations kept.

    Raises
    ------

    ValueError
      Two have one name: a configuration is picked by its name.
    """
    names = [config.getName() for config in configs]
    twice = sorted({name for name in names if names.count(name) > 1})
    if twice:
      raise ValueError('run configurations named alike: %s' % (
          ', '.join(twice)))
    self.__run_configs__ = list(configs)

  def _putFirst(self, kept: List[str], new: str) -> List[str]:
    """Gives a list with an entry first, once, no longer than 'KEPT'."""
    return ([new] + [old for old in kept if old != new])[:self.KEPT]

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, path: str) -> None:
    """An empty session kept at a path."""
    self.__session_path__ = path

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

  def save(self) -> None:
    """Writes the session, in one step, so a run stopped while writing
    leaves the session before."""
    record = {
        'format': self.FORMAT, 'version': self.VERSION,
        'folder': self.__session_folder__,
        'files': [list(pair) for pair in self.getFiles()],
        'current': self.__session_current__,
        'split': self.__session_split__,
        'layout': self.__session_layout__,
        'recentFolders': self.getRecentFolders(),
        'recentFiles': self.getRecentFiles(),
        'fontSize': self.getFontSize(),
        'breakpoints': self.getBreakpoints(),
        'bookmarks': self.getBookmarks(),
        'breakpointSettings': {path: {str(line): setting for line, setting
                                      in lines.items()} for path, lines in
                               self.getBreakpointSettings().items()},
        'watches': self.getWatches(),
        'settings': self.getSettings().toRecord(),
        'runConfigs': [config.toRecord() for config in self.getRunConfigs()],
    }
    folder = os.path.dirname(self.__session_path__)
    os.makedirs(folder, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=folder, suffix='.part')
    with os.fdopen(handle, 'w', encoding='utf-8') as file:
      json.dump(record, file, indent=2)
    os.replace(temporary, self.__session_path__)
