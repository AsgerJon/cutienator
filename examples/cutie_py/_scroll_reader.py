"""ScrollReader reads the scrolls of a run of the four horsemen: what each
system built of the rituals, and what it left out and why."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import glob
import json
import os
import re
import sys
import zipfile
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  State = Tuple[str, str]


class ScrollReader:
  """
  The scrolls of one run of the workflow 'four-horsemen.yml', each the
  artifact one system handed over, 'scrolls-linux', 'scrolls-mac',
  'scrolls-intel-mac' and 'scrolls-windows': its report,
  'horsemen/report.txt', and beside each target file the file of what
  'summon' left out of it there, 'libcutienator_QtGui.left_out.json'.

  A folder of scrolls holds each as the zip file GitHub gives,
  'scrolls-linux.zip', or as a folder unpacked, 'linux' or
  'scrolls-linux'; where several are, the newest is read. Only the
  report and the files of what was left out are read, never the
  libraries.

  'findState' says how a ritual stands on each system: 'offered', in
  the library; 'left out', with what the compiler or the linker said;
  'absent', where the system builds no such file, as one of
  Objective-C++ off macOS, or its Qt lacks the part; 'unknown', where
  no scroll of the system is, or its run ended before its report.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def findScrollFolder(cls, root: Optional[str]) -> Optional[str]:
    """Gives the folder of the newest scrolls in a project: its folder
    'tmp' where it holds zip files of scrolls, or the newest of the
    folders 'tmp/scratch/scrolls_*' they were unpacked into; None where
    none is."""
    if not root:
      return None
    candidates = []
    folder = os.path.join(root, 'tmp')
    if os.path.isdir(folder):
      candidates.append(folder)
    candidates.extend(glob.glob(os.path.join(root, 'tmp', 'scratch',
                                             'scrolls_*')))
    best, newest = None, None
    for candidate in candidates:
      stamps = [os.path.getmtime(source) for source in cls._findSources(
          candidate).values()]
      if stamps and (newest is None or max(stamps) > newest):
        best, newest = candidate, max(stamps)
    return best

  @classmethod
  def _findSources(cls, folder: str) -> Dict[str, str]:
    """Gives the scroll of each system in a folder, a zip file or a
    folder, the newest where several are."""
    found = {}
    try:
      names = os.listdir(folder)
    except OSError:
      return found
    for key, _ in cls.SYSTEMS:
      pattern = re.compile(r'^(scrolls-)?%s( \(\d+\))?(\.zip)?$' % (
          re.escape(key)))
      best = None
      for name in names:
        path = os.path.join(folder, name)
        if pattern.match(name) is None:
          continue
        if name.endswith('.zip') != os.path.isfile(path):
          continue
        if best is None or os.path.getmtime(path) > os.path.getmtime(best):
          best = path
      if best is not None:
        found[key] = best
    return found

  @staticmethod
  def _readReport(text: str) -> Dict[str, Any]:
    """Gives what a report says: 'system', 'verdict', 'targets', the
    line of the target files, and 'lacking', the parts with ritual files
    the Qt there lacks."""
    report = {'system': '', 'verdict': '', 'targets': '', 'lacking': []}
    for line in text.splitlines():
      key, _, value = line.partition(':')
      key, value = key.strip().lower(), value.strip()
      if key == 'system':
        report['system'] = value
      elif key == 'verdict':
        report['verdict'] = value
      elif key == 'target files':
        report['targets'] = value
      elif key == 'parts with ritual files this qt lacks':
        report['lacking'] = value.split()
    return report

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SYSTEMS = (
      ('linux', 'Linux'),
      ('mac', 'macOS, Apple silicon'),
      ('intel-mac', 'macOS, Intel'),
      ('windows', 'Windows'),
  )
  LEFT_OUT = re.compile(r'libcutienator_(\w+)\.left_out\.json$')

  #  Fallback Variables

  #  Private Variables
  __scroll_folder__ = None
  __scroll_reports__ = None
  __scroll_left__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFolder(self) -> str:
    """Gives the folder of the scrolls."""
    return self.__scroll_folder__

  def getSystems(self) -> List[str]:
    """Gives the systems a scroll of is here, by key, as 'linux'."""
    return [key for key, _ in self.SYSTEMS if key in self.__scroll_left__]

  def getReport(self, system: str) -> Optional[Dict[str, Any]]:
    """Gives what the report of a system says, see '_readReport', or
    None where its scroll has none or no scroll of it is here."""
    report = self.__scroll_reports__.get(system)
    return None if report is None else dict(report)

  def getLeftOut(self, system: str, part: str
                 ) -> Dict[str, Dict[str, Any]]:
    """Gives what a system left out of the target file of a part, by
    ritual file, as the file of it says: under 'ritual files', each
    with 'leftOut', the rituals by name, each with the function and
    why, and 'whole', why the whole file was refused, or None."""
    return dict(self.__scroll_left__.get(system, {}).get(part, {}))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, folder: str) -> None:
    """The scrolls in a folder, read at once."""
    if not os.path.isdir(folder):
      raise NotADirectoryError("No folder of scrolls at '%s'." % folder)
    self.__scroll_folder__ = os.path.abspath(folder)
    self.__scroll_reports__ = {}
    self.__scroll_left__ = {}
    for system, source in self._findSources(folder).items():
      self._readSource(system, source)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readSource(self, system: str, source: str) -> None:
    """Reads the report and the files of what was left out of the scroll
    of one system, a zip file or a folder."""
    texts = {}
    if source.endswith('.zip'):
      with zipfile.ZipFile(source) as archive:
        for name in archive.namelist():
          if self._isWanted(name):
            texts[name] = archive.read(name).decode('utf-8')
    else:
      for folder, _, names in os.walk(source):
        for name in names:
          path = os.path.join(folder, name)
          if self._isWanted(path):
            with open(path, encoding='utf-8') as file:
              texts[path] = file.read()
    left = {}
    for name, text in texts.items():
      match = self.LEFT_OUT.search(name.replace('\\', '/'))
      if match is None:
        self.__scroll_reports__[system] = self._readReport(text)
      else:
        left[match.group(1)] = json.loads(text).get('ritual files') or {}
    self.__scroll_left__[system] = left

  def _isWanted(self, name: str) -> bool:
    """Tells whether a file of a scroll is one this reads."""
    name = name.replace('\\', '/')
    return name.endswith('horsemen/report.txt') or (
        self.LEFT_OUT.search(name) is not None)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def findState(self, system: str, part: str, ritualFile: str,
                name: str) -> State:
    """Gives how a ritual stands on a system, see the class, and why:
    the ritual file as the scrolls name it, from the ritual folder, as
    'QtCoreRituals/q_timer.cpp'."""
    if system not in self.__scroll_left__:
      return 'unknown', 'No scroll of this system is here.'
    report = self.__scroll_reports__.get(system)
    if report is None:
      return 'unknown', 'Its run ended before it wrote its report.'
    if part in report['lacking']:
      return 'absent', 'The Qt there lacks %s.' % part
    if ritualFile.endswith('.mm') and 'mac' not in system:
      return 'absent', 'A file of Objective-C++, built on macOS only.'
    entry = self.__scroll_left__[system].get(part, {}).get(
        ritualFile.replace('\\', '/'))
    if entry is not None and name in (entry.get('leftOut') or {}):
      return 'left out', entry['leftOut'][name][1]
    return 'offered', 'In the library of %s.' % part

  def findStates(self, part: str, ritualFile: str, name: str
                 ) -> List[Tuple[str, str, str, str]]:
    """Gives how a ritual stands on each system, in the order Linux,
    macOS on Apple silicon, macOS on Intel, Windows: (key, title,
    state, why)."""
    return [(key, title) + self.findState(key, part, ritualFile, name)
            for key, title in self.SYSTEMS]

  @classmethod
  def findLocalState(cls, occultFolder: str, part: str, ritualFile: str,
                     name: str) -> State:
    """Gives how a ritual stands on this machine, as its last 'summon'
    left the target file of the part in the occult folder: 'absent'
    where it made none, or the file is of Objective-C++ off macOS."""
    stem = os.path.join(occultFolder, 'libcutienator_%s' % part)
    if not [path for path in glob.glob(stem + '.*')
            if not path.endswith('.json')]:
      return 'absent', "'summon' made no target file of %s here." % part
    if ritualFile.endswith('.mm') and sys.platform != 'darwin':
      return 'absent', 'A file of Objective-C++, built on macOS only.'
    try:
      with open(stem + '.left_out.json', encoding='utf-8') as file:
        files = json.load(file).get('ritual files') or {}
    except OSError:
      files = {}
    entry = files.get(ritualFile.replace('\\', '/')) or {}
    if name in (entry.get('leftOut') or {}):
      return 'left out', entry['leftOut'][name][1]
    return 'offered', 'In the library of %s.' % part
