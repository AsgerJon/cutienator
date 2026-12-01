"""ProfileResults are what ProfileAgent measured of a run, sorted and
filtered as the profile window shows them."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List, Optional, Tuple

  Function = Dict[str, Any]


class ProfileResults:
  """
  What a run under the profiler measured, see 'ProfileAgent': how long
  it ran, its exit code and the functions it called. 'findFunctions'
  gives them sorted by one of 'SORTS', the most first, those whose name
  or file holds a text, and those of Python's own builtins left out
  where asked. 'describe' gives the text and the detail of a row, and
  'findPlace' the file and line a function opens at, or None for a
  builtin, which has none.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The orders, by the key of a function they sort by.
  SORTS = ('total', 'own', 'calls')

  #  Fallback Variables

  #  Private Variables
  __profile_seconds__ = 0.0
  __profile_code__ = 0
  __profile_functions__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSeconds(self) -> float:
    """Gives how long the run took, in seconds."""
    return self.__profile_seconds__

  def getCode(self) -> int:
    """Gives the exit code of the run."""
    return self.__profile_code__

  def getCount(self) -> int:
    """Gives how many functions the profiler saw."""
    return len(self.__profile_functions__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, record: Dict[str, Any]) -> None:
    """
    The results a record of the agent holds.

    Raises
    ------

    ValueError
      The record is not one the agent writes.
    """
    try:
      functions = [dict(one) for one in record['functions']]
      keys = ('file', 'line', 'name', 'calls', 'primitive', 'own',
              'total')
      for one in functions:
        missing = [key for key in keys if key not in one]
        if missing:
          raise KeyError(missing[0])
      self.__profile_seconds__ = float(record['seconds'])
      self.__profile_code__ = int(record['code'])
    except (KeyError, TypeError, ValueError) as refusal:
      raise ValueError('No profile of a run: %r.' % (refusal,)) from None
    self.__profile_functions__ = functions

  @classmethod
  def load(cls, path: str) -> ProfileResults:
    """
    Gives the results the agent wrote to a file.

    Raises
    ------

    ValueError
      The file is not there, or holds no profile of a run.
    """
    try:
      with open(path, encoding='utf-8') as file:
        record = json.load(file)
    except (OSError, ValueError) as refusal:
      raise ValueError('No profile was written: %s.' % refusal) from None
    if not isinstance(record, dict):
      raise ValueError('No profile of a run in %s.' % path)
    return cls(record)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def isBuiltin(function: Function) -> bool:
    """Tells whether a function is one of Python's own, with no file."""
    return function['file'] == '~' or function['file'].startswith('<')

  def findFunctions(self, sort: str = 'total', text: str = '',
                    builtins: bool = True) -> List[Function]:
    """
    Gives the functions, sorted by a key of 'SORTS', the most first,
    those whose name or file holds a text, case not counting, and the
    builtins only where asked.

    Raises
    ------

    ValueError
      The order is none of 'SORTS'.
    """
    if sort not in self.SORTS:
      raise ValueError("The profile sorts by %s, not '%s'." % (
          ', '.join(self.SORTS), sort))
    wanted = text.lower()
    found = [one for one in self.__profile_functions__
             if (builtins or not self.isBuiltin(one)) and (
                 wanted in one['name'].lower() or (
                     wanted in one['file'].lower()))]
    return sorted(found, key=lambda one: (-one[sort], one['name']))

  @classmethod
  def describe(cls, function: Function,
               relative: Optional[str] = None) -> Tuple[str, str]:
    """Gives the text of a function's row, its name and where it is, a
    file under a folder given shown from it, and the detail, its times
    and calls."""
    if cls.isBuiltin(function):
      where = 'built in'
    else:
      path = function['file']
      if relative and os.path.abspath(path).startswith(
          os.path.abspath(relative) + os.sep):
        path = os.path.relpath(path, relative)
      where = '%s:%d' % (path, function['line'])
    calls = function['calls']
    detail = '%.3f s in all, %.3f s own, %d call%s' % (
        function['total'], function['own'], calls,
        '' if calls == 1 else 's')
    if function['primitive'] != calls:
      detail += ' (%d not by itself)' % function['primitive']
    return '%s  %s' % (function['name'], where), detail

  def findPlace(self, function: Function) -> Optional[Tuple[str, int]]:
    """Gives the file and line a function opens at, or None."""
    if self.isBuiltin(function):
      return None
    return function['file'], function['line']
