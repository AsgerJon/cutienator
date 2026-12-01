"""SetupRunner runs the steps that make the environment of a project, one
after another, in the panel Run: 'python -I _setup_runner.py STEPS'."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import json
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, List


class SetupRunner:
  """
  Runs the steps that make or update the environment of a project, as
  'EnvironmentManager' plans them, one after another, as a program of
  its own with Python's standard library alone, so that the panel Run
  shows them as one run. Each step is a title, a command and the folder
  it runs in, given together as JSON. Each is told before it runs, as
  '$ command'; the first that fails ends the run with its code.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def runStep(step: Dict[str, Any]) -> int:
    """Runs a step, telling it first; gives the code it ended with."""
    command = step['command']
    print('== %s' % step['title'], flush=True)
    print('$ %s' % subprocess.list2cmdline(command), flush=True)
    try:
      return subprocess.call(command, cwd=step['folder'])
    except OSError as refusal:
      print('It could not start: %s' % refusal, flush=True)
      return 127

  @classmethod
  def main(cls, arguments: List[str]) -> int:
    """Runs the steps given as JSON, until one fails."""
    if len(arguments) != 1:
      sys.stderr.write('Usage: _setup_runner.py STEPS\n')
      return 2
    steps = json.loads(arguments[0])
    for step in steps:
      code = cls.runStep(step)
      if code:
        print('== %s failed, with code %d.' % (step['title'], code),
              flush=True)
        return code
    print('== Done.', flush=True)
    return 0

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables


if __name__ == '__main__':
  sys.exit(SetupRunner.main(sys.argv[1:]))
