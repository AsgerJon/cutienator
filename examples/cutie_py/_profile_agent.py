"""ProfileAgent runs a program under Python's profiler for CutiePy, run by
the project's own Python: 'python _profile_agent.py OUT SCRIPT [ARG...]'
or 'python _profile_agent.py OUT -m MODULE [ARG...]'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import cProfile
import json
import os
import pstats
import runpy
import sys
import time
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List


class ProfileAgent:
  """
  Runs a script, or a module as 'python -m' runs it, under 'cProfile',
  as a program of its own with Python's standard library alone, so that
  it runs in the environment of the project, whatever Python that is,
  and writes what the profiler measured to a file of JSON, which CutiePy
  reads after the run; see 'ProfileResults'. The program runs as it
  would by itself: its arguments, its folder first on the path of
  imports, what it prints where it goes; its exit code is the agent's.

  The file holds 'seconds', how long the program ran, 'code', its exit
  code, and 'functions', one for each function the profiler saw: its
  'file', 'line' and 'name', 'calls' and 'primitive', the calls not by
  itself, 'own', the seconds in it alone, and 'total', with what it
  called.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def collect(profiler: cProfile.Profile) -> List[Dict[str, Any]]:
    """Gives what a profiler measured, a dict for each function."""
    stats = pstats.Stats(profiler)
    functions = []
    for (path, line, name), values in stats.stats.items():
      primitive, calls, own, total = values[:4]
      functions.append({'file': path, 'line': line, 'name': name,
                        'calls': calls, 'primitive': primitive,
                        'own': own, 'total': total})
    return functions

  @classmethod
  def main(cls, arguments: List[str]) -> int:
    """Runs the program the arguments name under the profiler, writes
    what it measured, and gives the program's exit code."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path[:] = [item for item in sys.path
                   if os.path.abspath(item or '.') != here]
    out, rest = arguments[0], arguments[1:]
    module = rest[0] == '-m'
    target = rest[1] if module else rest[0]
    sys.argv = [target] + rest[2 if module else 1:]
    sys.path.insert(0, os.getcwd() if module else os.path.dirname(
        os.path.abspath(target)))
    profiler = cProfile.Profile()
    code = 0
    started = time.perf_counter()
    profiler.enable()
    try:
      if module:
        runpy.run_module(target, run_name='__main__', alter_sys=True)
      else:
        runpy.run_path(target, run_name='__main__')
    except SystemExit as leaving:
      code = leaving.code if isinstance(leaving.code, int) else (
          0 if leaving.code is None else 1)
      if leaving.code is not None and not isinstance(leaving.code, int):
        print(leaving.code, file=sys.stderr)
    except BaseException:
      code = 1
      raise
    finally:
      profiler.disable()
      seconds = time.perf_counter() - started
      with open(out, 'w', encoding='utf-8') as file:
        json.dump({'seconds': seconds, 'code': code,
                   'functions': cls.collect(profiler)}, file)
    return code


if __name__ == '__main__':
  sys.exit(ProfileAgent.main(sys.argv[1:]))
