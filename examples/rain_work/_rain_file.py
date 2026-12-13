"""RainFile reads and writes the files of RainWork, '.rain'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
import tempfile
from typing import TYPE_CHECKING

from worktoy.waitaminute import TypeException

from ._sheet import Sheet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  pass


class RainFile:
  """
  The file of RainWork, ending in '.rain': a text file of JSON, so it
  can be read and written by hand as well.

  What it holds
  -------------

  - 'kind' and 'version': 'RainWork' and 1.
  - 'syntax': the syntax the lines are read in, 'python' or
    'mathematics'; see 'LineReader'. A file without it is 'python'.
  - 'look': the options of the look of the plane it sets, by key, as
    its axes and legend; see 'PlaneLook'.
  - 'lines': each line, its 'text', its 'color' as '#rrggbb', whether
    it is 'shown', the 'seeds' of its solution curves as pairs of 'x'
    and 'y', and its 'style': the options of its look, by key, see
    'StyleOption'.
  - 'parameters': each parameter the lines use, its 'name', 'value',
    the range from 'low' to 'high', the seconds of a sweep, 'period',
    and whether it turns at the ends, 'bounce'.
  - 'view': the middle of the plane in view, 'x' and 'y', and the
    pixels of one unit, 'unit'.

  A file is written beside the one it replaces first, and put in its
  place when whole, so a failed save leaves the old file as it was.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  SUFFIX = '.rain'
  KIND = 'RainWork'
  VERSION = 1

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def write(cls, sheet: Sheet, path: str) -> None:
    """
    Writes a sheet to a file, and makes it the file of the sheet.

    Raises
    ------

    TypeException
      The sheet is not a 'Sheet'.
    OSError
      The file cannot be written.
    """
    if not isinstance(sheet, Sheet):
      raise TypeException('sheet', sheet, Sheet)
    data = {'kind': cls.KIND, 'version': cls.VERSION}
    data.update(sheet.toData())
    text = json.dumps(data, indent=2, ensure_ascii=False)
    folder = os.path.dirname(os.path.abspath(path))
    handle, temporary = tempfile.mkstemp(suffix=cls.SUFFIX, dir=folder)
    try:
      with os.fdopen(handle, 'w', encoding='utf-8') as stream:
        stream.write(text + '\n')
      os.replace(temporary, path)
    except BaseException:
      if os.path.exists(temporary):
        os.remove(temporary)
      raise
    sheet.setFilePath(path)
    sheet.setModified(False)

  @classmethod
  def read(cls, sheet: Sheet, path: str) -> None:
    """
    Reads a file into a sheet, which it replaces.

    Raises
    ------

    OSError
      The file cannot be read.
    ValueError
      The file is no file of RainWork, or of a later version.
    """
    with open(path, encoding='utf-8') as stream:
      try:
        data = json.load(stream)
      except ValueError as error:
        infoSpec = """'%s' is no file of RainWork: %s"""
        raise ValueError(infoSpec % (path, error)) from None
    if not isinstance(data, dict) or data.get('kind') != cls.KIND:
      infoSpec = """'%s' is no file of RainWork."""
      raise ValueError(infoSpec % path)
    if data.get('version', 0) > cls.VERSION:
      infoSpec = """'%s' is of a later version of RainWork, %r."""
      raise ValueError(infoSpec % (path, data.get('version')))
    try:
      sheet.load(data, path)
    except (KeyError, TypeError) as error:
      infoSpec = """'%s' holds something RainWork cannot read: %s"""
      raise ValueError(infoSpec % (path, error)) from None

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
